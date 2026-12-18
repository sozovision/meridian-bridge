# Tracker guide

Open `tracker.csv` in Google Sheets (File → Import) or Excel. One row per business.

**status** moves in this order:
`applied` → `booked` → `done` → `recap sent` → `converted` / `not now` / `no reply`

**source**: walk-in · luma · eventbrite · meetup · facebook · instagram · BIA/partner · referral · clinic

**session_type**: in person · video

**free_design**: menu board · window sign · IG template · Maps cover · other

**offer_expiry** = session date + 14 days. In Sheets: `=K2+14` (session_date is column K).

**plan** (if converted): small pocket · big pocket · + brand foundation kit

## Goals for round one (by end of Feb 2027)
| Measure | Goal |
| --- | --- |
| 1:1 sessions done | 10 |
| Before/after stories published | 3+ |
| Paid setups | 3+ (30%) |
| Partner clinics booked | 1+ |

## Clinic attendees
Keep group-clinic sign-ups in a second tab (`name, shop, email, instagram, event, date, wants_1to1`). Move anyone with `wants_1to1 = yes` into the main tracker as `applied`, with `clinic_attended = yes`.
