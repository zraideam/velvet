namespace Bloxstrap.Enums
{
    public enum Theme
    {
        [EnumName(FromTranslation = "Common.SystemDefault")]
        Default,
        Light,
        Dark,

        // Velvet: dark theme in the logo's colours (velvet body, gold crown).
        // Appended last so existing Settings.json values (stored as ints) keep their meaning.
        [EnumName(StaticName = "Velvet")]
        Velvet,

        // Velvet 2.0: amethyst/cyberpunk — deep purple base, electric cyan accents, magenta highlights.
        [EnumName(StaticName = "Velvet 2.0")]
        Velvet2,

        // Velvet 3.0 "Gradient Orb": radial amethyst→cyan gradient, glassmorphism, neon accents.
        // Matches icon 04_gradient_orb aesthetic.
        [EnumName(StaticName = "Velvet 3.0")]
        Velvet3,

        // Velvet Orb: 100% new theme built from scratch for Icon 04 (radial gradient orb, glassmorphism, neon)
        [EnumName(StaticName = "Velvet Orb")]
        VelvetOrb
    }
}
