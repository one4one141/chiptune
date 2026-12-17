# Data refresh

The GitHub Actions workflow downloads the source engine CSV, filters obvious heavy/non-car classes, classifies van-like body/model labels, and regenerates the static JSON API. Run it manually from **Actions → Refresh vehicle catalogue → Run workflow** or it runs weekly.

Source: [gor3a/vehicle-makes-models](https://github.com/gor3a/vehicle-makes-models), compiled from publicly available vehicle specification information and published under ODbL 1.0. Chiptune's filtered/adapted database retains source attribution and license metadata. Review the source's current [data license](https://github.com/gor3a/vehicle-makes-models/blob/main/LICENSE-DATA) and [ODbL terms](https://opendatacommons.org/licenses/odbl/1-0/).

This is an automated initial filter, not a definitive vehicle-type audit: records without explicit body classification may default to car, and van detection relies on available labels. ECU IDs and Stage tuning claims are not included unless independently sourced; missing tuning data stays null.
