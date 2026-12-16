using Microsoft.Win32;

namespace Bloxstrap.Extensions
{
    public static class ThemeEx
    {
        /// <summary>
        /// Resolves to Light or Dark. Velvet, Velvet2, Velvet3, and VelvetOrb count as Dark.
        /// </summary>
        public static Theme GetFinal(this Theme dialogTheme)
        {
            if (dialogTheme == Theme.Velvet || dialogTheme == Theme.Velvet2 || dialogTheme == Theme.Velvet3 || dialogTheme == Theme.VelvetOrb)
                return Theme.Dark;

            if (dialogTheme != Theme.Default)
                return dialogTheme;

            using var key = Registry.CurrentUser.OpenSubKey("SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\Themes\\Personalize");

            if (key?.GetValue("AppsUseLightTheme") is int value && value == 0)
                return Theme.Dark;

            return Theme.Light;
        }
    }
}
