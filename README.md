<p align="center">
  <img src="cards/logo.svg" width="96" alt="Fitbit Air Dashboard logo">
</p>

<h1 align="center">Fitbit Air Dashboard</h1>

<p align="center">A free, WHOOP-style dashboard for your Fitbit Air: Recovery, Strain, Sleep, Stress, Readiness and Body age, updated every hour.</p>

<p align="center">
  <a href="https://bprakash37.github.io/fit/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="cards/try-dark.svg">
      <img src="cards/try-light.svg" width="564" alt="Try now: open the Fitbit Air Dashboard">
    </picture>
  </a>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="cards/users-dark.svg">
    <img src="cards/users-light.svg" width="564" alt="Places taken">
  </picture>
</p>

## How to start

1. Tap **Try now** and sign in with the Google account your Fitbit uses.
2. Google says the app isn't verified (it's a free personal project). Tap **Advanced**, then **Go to the app**, and allow it.
3. Read what the dashboard uses your data for, then tap **Connect Google Health** and allow read-only access.
4. Your last 60 days load, and from then on it updates every hour by itself.

On iPhone, open the link in Safari and use **Share → Add to Home Screen** for an app icon.

## What you get

- **Recovery, Strain and Sleep** rings, like WHOOP
- **Readiness** and overnight **Stress**
- **Body age** and pace of aging, based on 9 habits over 6 months
- A **heart-rate** day view with zones and workouts
- Resting heart rate, HRV, breathing rate, blood oxygen, skin temperature and bedtime trends
- Light and dark mode, and local weather

## Privacy

- Each person's data is kept in private storage inside **their own Google account**. Nobody else, including the owner of this project, can see it in the dashboard.
- Access to Google Health is **read-only**. The dashboard can't change or delete anything.
- Health data is never sold, shared or sent anywhere else.
- **Leave any time:** Settings → *Disconnect and delete my data* revokes access and deletes everything stored for you.
- The places counter above only counts anonymous random IDs, and refreshes every hour. No names or emails are stored.

Full details: [privacy policy](https://bprakash37.github.io/fitbit-dashboard-privacy/).

## Limits

Places are limited to **95 people**. When they're all taken, the sign-up screen says the dashboard is full and new sign-ups are refused. Google also caps unverified apps at 100 accounts over the app's lifetime, so a place freed when someone leaves can't always be reused.

## How it works

Your Fitbit syncs to Google Health through the Google Health app on your phone. This dashboard is a Google Apps Script web app that runs under your own Google account: every hour it reads your new data from the Google Health API and stores it privately for you. Scores are calculated in your browser.

Free to use. Not affiliated with Fitbit, Google or WHOOP.
