using System.Globalization;

namespace Bloxstrap.Integrations
{
    /// <summary>
    /// PSYstrap: helper for rejoining Roblox games. Builds the roblox:// deep link and launches the bootstrapper.
    /// Thread-safe rejoin attempt tracking (max 3 per 10 minutes) shared by ClientCare and AutoRejoin.
    /// </summary>
    public static class RejoinHelper
    {
        private const string LOG_IDENT = "RejoinHelper";
        private static readonly object Lock = new();
        private static string? _historyFile;

        public static string HistoryFile => _historyFile ??= Path.Combine(Paths.Base, "Rejoins.txt");

        /// <summary>
        /// Builds a roblox:// deep link for the given game/server.
        /// Private server with accessCode -> linkCode parameter.
        /// Public server with jobId -> gameInstanceId parameter.
        /// Otherwise just placeId.
        /// </summary>
        public static string BuildLink(long placeId, string? jobId, string? accessCode, bool isPrivate)
        {
            if (isPrivate && !String.IsNullOrEmpty(accessCode))
            {
                return $"roblox://experiences/start?placeId={placeId}&linkCode={Uri.EscapeDataString(accessCode)}";
            }

            if (!String.IsNullOrEmpty(jobId))
            {
                return $"roblox://experiences/start?placeId={placeId}&gameInstanceId={Uri.EscapeDataString(jobId)}";
            }

            return $"roblox://experiences/start?placeId={placeId}";
        }

        /// <summary>
        /// Launches PSYstrap with the -player argument pointing at the given deep link.
        /// </summary>
        public static void Rejoin(long placeId, string? jobId, string? accessCode, bool isPrivate)
        {
            string link = BuildLink(placeId, jobId, accessCode, isPrivate);
            App.Logger.WriteLine(LOG_IDENT, $"Rejoining {placeId} via deep link");

            try
            {
                Process.Start(Paths.Process, $"-player \"{link}\"");
            }
            catch (Exception ex)
            {
                App.Logger.WriteException(LOG_IDENT, ex);
            }
        }

        /// <summary>
        /// Records a rejoin attempt. Returns true if under the limit (max 3 in 10 minutes), false if limit exceeded.
        /// Thread-safe, used by both ClientCare and AutoRejoin.
        /// </summary>
        public static bool RecordAttempt()
        {
            lock (Lock)
            {
                try
                {
                    var cutoff = DateTime.Now.AddMinutes(-10);
                    var recent = File.Exists(HistoryFile)
                        ? File.ReadAllLines(HistoryFile)
                            .Select(line => DateTime.TryParse(line, CultureInfo.InvariantCulture, DateTimeStyles.RoundtripKind, out var time) ? time : DateTime.MinValue)
                            .Where(time => time > cutoff)
                            .ToList()
                        : new List<DateTime>();

                    if (recent.Count >= 3)
                        return false;

                    recent.Add(DateTime.Now);
                    File.WriteAllLines(HistoryFile, recent.Select(time => time.ToString("o", CultureInfo.InvariantCulture)));
                    return true;
                }
                catch
                {
                    return true;
                }
            }
        }
    }
}