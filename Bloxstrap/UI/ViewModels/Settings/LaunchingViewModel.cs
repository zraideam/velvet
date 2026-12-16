using System.Collections.ObjectModel;
using System.Windows.Input;

using CommunityToolkit.Mvvm.Input;

using Bloxstrap.Integrations;
using Bloxstrap.Models.Persistable;

namespace Bloxstrap.UI.ViewModels.Settings
{
    /// <summary>PSYstrap: Settings > AFK &amp; launching. Saved with the Save button (which also updates Windows).</summary>
    public class LaunchingViewModel : NotifyPropertyChangedViewModel
    {
        private static LaunchingSettings Launch => App.Settings.Prop.Launching;

        public LaunchingViewModel()
        {
            foreach (var favourite in Launch.Favourites)
                Favourites.Add(favourite);

            foreach (var entry in Launch.Schedule)
                Schedule.Add(new ScheduleRow(entry));

            LoadHistory();
        }

        #region Favourites
        public ObservableCollection<FavouriteGame> Favourites { get; } = new();

        public string NewFavourite { get; set; } = "";

        private string _favouriteStatus = "";
        public string FavouriteStatus { get => _favouriteStatus; private set { _favouriteStatus = value; OnPropertyChanged(nameof(FavouriteStatus)); } }

        public ICommand AddFavouriteCommand => new AsyncRelayCommand(() => AddFavouriteAsync(NewFavourite));

        public ICommand AddCurrentGameCommand => new AsyncRelayCommand(async () =>
        {
            var session = ActivitySessions.CurrentSession;

            if (session is null || session.PlaceId == 0)
                FavouriteStatus = "You're not in a game right now.";
            else
                await AddFavouriteAsync(session.PlaceId.ToString());
        });

        public ICommand PlayFavouriteCommand => new RelayCommand<FavouriteGame>(f => { if (f is not null) _ = Launching.LaunchAsync(f); });

        public ICommand ShortcutCommand => new AsyncRelayCommand<FavouriteGame>(async f =>
        {
            if (f is null)
                return;

            // the shortcut points at the favourite by ID, so it has to be saved for the shortcut to work
            App.Settings.Save();
            FavouriteStatus = await Launching.CreateShortcutAsync(f) is string path
                ? $"Made \"{Path.GetFileName(path)}\" on your desktop."
                : "Couldn't make the shortcut (check the log).";
        });

        public ICommand ServersCommand => new RelayCommand<FavouriteGame>(f => { if (f is not null) Process.Start(Paths.Process, $"-servers {f.PlaceId}"); });

        public ICommand OpenServerBrowserCommand => new RelayCommand(() => Process.Start(Paths.Process, "-servers"));

        public ICommand DeleteFavouriteCommand => new RelayCommand<FavouriteGame>(f =>
        {
            if (f is null)
                return;

            Favourites.Remove(f);
            Launch.Favourites.Remove(f);

            // scheduled launches of it go too
            foreach (var row in Schedule.Where(r => r.Entry.FavouriteId == f.Id).ToList())
            {
                Schedule.Remove(row);
                Launch.Schedule.Remove(row.Entry);
            }

            OnPropertyChanged(nameof(FavouriteChoices));
        });

        private async Task AddFavouriteAsync(string text)
        {
            FavouriteStatus = "Looking it up...";
            var favourite = await Launching.FavouriteFromLinkAsync(text);

            if (favourite is null)
            {
                FavouriteStatus = "Paste a game link, a private server link or a place ID.";
                return;
            }

            Favourites.Add(favourite);
            Launch.Favourites.Add(favourite);
            OnPropertyChanged(nameof(FavouriteChoices));

            NewFavourite = "";
            OnPropertyChanged(nameof(NewFavourite));
            FavouriteStatus = "";
        }

        public bool StartWithWindows
        {
            get => Launch.StartWithWindows;
            set => Launch.StartWithWindows = value;
        }
        #endregion

        #region Schedule
        public class ScheduleRow : NotifyPropertyChangedViewModel
        {
            public ScheduledLaunch Entry { get; }

            public ScheduleRow(ScheduledLaunch entry) => Entry = entry;

            public string FavouriteId { get => Entry.FavouriteId; set => Entry.FavouriteId = value; }

            public string Time
            {
                get => Entry.Time;
                set
                {
                    Entry.Time = value;
                    OnPropertyChanged(nameof(TimeValid));
                }
            }

            public bool TimeValid => TimeSpan.TryParse(Entry.Time, out var t) && t < TimeSpan.FromDays(1);

            public int StopAfterMinutes { get => Entry.StopAfterMinutes; set => Entry.StopAfterMinutes = value; }

            public bool Enabled { get => Entry.Enabled; set => Entry.Enabled = value; }
        }

        public ObservableCollection<ScheduleRow> Schedule { get; } = new();

        public IEnumerable<FavouriteGame> FavouriteChoices => Favourites.ToList();

        public IReadOnlyList<KeyValuePair<int, string>> StopChoices { get; } = new List<KeyValuePair<int, string>>
        {
            new(0, "Leave it open"),
            new(30, "Close after 30m"),
            new(60, "Close after 1h"),
            new(120, "Close after 2h"),
            new(240, "Close after 4h"),
            new(480, "Close after 8h"),
            new(720, "Close after 12h")
        };

        public string ScheduleStatus => Favourites.Count == 0 ? "Add a favourite first, then schedule it here." : "Times are your PC's time. Save to put them in Windows.";

        public ICommand AddScheduleCommand => new RelayCommand(() =>
        {
            if (Favourites.Count == 0)
                return;

            var entry = new ScheduledLaunch { FavouriteId = Favourites[0].Id, Time = DateTime.Now.AddHours(1).ToString("HH:00") };
            Launch.Schedule.Add(entry);
            Schedule.Add(new ScheduleRow(entry));
        });

        public ICommand DeleteScheduleCommand => new RelayCommand<ScheduleRow>(row =>
        {
            if (row is null)
                return;

            Schedule.Remove(row);
            Launch.Schedule.Remove(row.Entry);
        });
        #endregion

        #region AFK setup
        private string _setupStatus = "";
        public string SetupStatus { get => _setupStatus; private set { _setupStatus = value; OnPropertyChanged(nameof(SetupStatus)); } }

        public ICommand OpenAfkSetupCommand => new RelayCommand(() =>
        {
            if (!Favourites.Any(f => f.OpenAtStartup))
            {
                SetupStatus = "Tick \"Part of my AFK setup\" on some favourites first.";
                return;
            }

            // saved first, so the setup that opens is the one on screen
            App.Settings.Save();
            Process.Start(Paths.Process, "-afksetup");
            SetupStatus = "Opening them, about 12 seconds apart. The windows get tiled once they're all open.";
        });

        public ICommand AfkSetupShortcutCommand => new RelayCommand(() =>
        {
            SetupStatus = Launching.CreateAfkSetupShortcut() is string path
                ? $"Made \"{Path.GetFileName(path)}\" on your desktop."
                : "Couldn't make the shortcut (check the log).";
        });
        #endregion

        #region History
        public record HistoryRow(string When, string What, string Detail);

        public ObservableCollection<HistoryRow> History { get; } = new();

        private string _historySummary = "";
        public string HistorySummary { get => _historySummary; private set { _historySummary = value; OnPropertyChanged(nameof(HistorySummary)); } }

        public ICommand RefreshHistoryCommand => new RelayCommand(LoadHistory);

        private void LoadHistory()
        {
            History.Clear();

            // Show rejoin attempts from RejoinHelper history
            var historyFile = RejoinHelper.HistoryFile;
            if (File.Exists(historyFile))
            {
                var lines = File.ReadAllLines(historyFile);
                foreach (var line in lines.TakeLast(40))
                {
                    if (DateTime.TryParse(line, System.Globalization.CultureInfo.InvariantCulture, System.Globalization.DateTimeStyles.RoundtripKind, out var time))
                    {
                        string when = time.Date == DateTime.Today ? time.ToString("HH:mm") : time.ToString("ddd HH:mm");
                        History.Add(new HistoryRow(when, "Auto-rejoin attempt", ""));
                    }
                }
            }

            HistorySummary = "Rejoin attempts (last 40). Auto-rejoin keeps you in the game after disconnects.";

            OnPropertyChanged(nameof(HistoryEmptyVisibility));
        }

        public System.Windows.Visibility HistoryEmptyVisibility => History.Count == 0 ? System.Windows.Visibility.Visible : System.Windows.Visibility.Collapsed;
        #endregion
    }
}