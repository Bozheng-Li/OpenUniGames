using UnityEngine;

// Absolute hinge pins on the unfolded page. The street atlas reserves only their feet.
internal static partial class ExploreVerges
{
    static readonly Vector2[] Trees =
    {
        new(-68.1f, 74.8f), new(-70.38f, 75.32f), new(-54.74f, 76.5f), new(-54.61f, 79.91f),
        new(-52.7f, 82.3f), new(-47.97f, 82f), new(-43.1f, 75.92f), new(-38.65f, 76.5f),
        new(-34.76f, 76.15f), new(-29.7f, 76.17f), new(-27.1f, 75.89f), new(-24f, 77.13f),
        new(-18.92f, 76.14f), new(-16.83f, 76.41f), new(-3.88f, 76.75f), new(0.81f, 77.41f),
        new(5.33f, 76.33f), new(11.8f, 77.68f), new(17.43f, 76.72f), new(20.87f, 76.04f),
        new(23.65f, 78.34f), new(31.89f, 80.78f), new(50.95f, 76.05f), new(50.98f, 79.46f),
        new(-48.8f, 63.22f), new(-50.26f, 66f), new(-40.38f, 65.18f), new(-34.51f, 65.33f),
        new(-28.78f, 65.12f), new(-23.19f, 65.12f), new(-18.66f, 65.05f), new(-5.34f, 65.49f),
        new(-1.97f, 65.44f), new(7.49f, 64.16f), new(12.15f, 65.16f), new(20.32f, 65.49f),
        new(30.64f, 65.7f), new(43.52f, 65f), new(47.61f, 65.13f), new(-54.89f, 13.5f),
        new(-55.21f, 18.1f), new(-54.07f, 30.84f), new(-53.89f, 34.85f), new(-52.15f, 39.27f),
        new(-52.94f, 45.65f), new(-53.44f, 49.85f), new(-52.92f, 53.62f), new(-52.36f, 57.89f),
        new(-48.62f, 48.9f), new(-47.35f, 46.13f), new(-46.26f, 42.04f), new(-46.03f, 53.2f),
        new(-44.48f, 55.37f), new(-38.31f, 59.89f), new(-27.17f, 50.86f), new(-45.11f, -1.89f),
        new(-40.39f, -2.27f), new(-37.87f, 3.4f), new(-38.29f, 7.82f), new(-30.84f, -1.69f),
        new(21.01f, -2.31f), new(23.95f, -1.7f), new(27.21f, -1.95f), new(31.33f, -2.08f),
        new(34.68f, 5.36f), new(38.04f, -1.79f), new(42.13f, -1.83f), new(44.46f, -1.54f),
        new(50.22f, -0.43f), new(51.64f, 1.46f), new(49.65f, 6.38f), new(46.39f, 10.75f),
        new(40.28f, 10.92f), new(60.03f, 3.7f), new(62.77f, 5.42f), new(67.5f, 10.14f),
        new(69.9f, 15.57f), new(73.06f, 18.31f), new(77.16f, 17.67f), new(78.47f, 29.07f),
        new(72.87f, 32.04f), new(72.95f, 35.91f), new(79.78f, 38.24f), new(54.31f, 56.74f),
        new(60.44f, 55.18f), new(63.78f, 56.3f), new(66.01f, 57.78f), new(68.67f, 62.01f),
        new(73.05f, 62.22f), new(78.73f, 61.82f), new(80.03f, 57.42f), new(77.65f, 51.41f),
        new(71.22f, 49.5f), new(68.25f, 45.46f), new(62.99f, 44.79f), new(59.39f, 43.35f),
        new(52.19f, 57.44f), new(47.3f, 61.7f), new(37.16f, 58.1f)
    };

    static readonly Vector2[] Seats =
    {
        new(-40.68f, 75.55f), new(-1.72f, 76.09f), new(14.7f, 76.1f), new(23.15f, 75.95f),
        new(39.23f, 64.88f), new(-7.87f, 60.82f), new(-47.66f, 51.6f), new(-48.65f, 44.2f),
        new(29.23f, -3.05f), new(49.24f, 4.09f), new(65.09f, 5.51f), new(74.75f, 50.07f),
        new(64.97f, 54.38f), new(56.75f, 57.92f)
    };

    static readonly Vector2[] Bins =
    {
        new(-36.43f, 75.43f), new(-22.11f, 75.56f), new(-0.75f, 75.67f), new(15.78f, 75.95f),
        new(24f, 75.29f), new(-18.91f, 61.79f), new(-34.87f, 60.87f), new(-44.52f, 40.56f),
        new(34.66f, 2.25f), new(73.58f, 20.52f), new(68.71f, 50.14f)
    };
}
