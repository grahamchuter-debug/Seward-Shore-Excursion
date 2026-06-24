# Image guide — Seward Shore Excursions

## Quick swap (no rebuild needed)

Replace any file below **keeping the same filename**. Refresh the browser preview (`http://localhost:8904`).

| File | Used on |
|------|---------|
| `hero-seward.png` | Homepage hero |
| `best-seward-excursions.png` | Excursions hub hero |
| `seward-cruise-port.png` | Port guide hero |
| `seward-wildlife.png` | Wildlife guide hero |
| `kenai-fjords.png` | Kenai Fjords guide + Kenai Fjords Wildlife Cruise |
| `glacier-wildlife-cruise.png` | Glacier & Wildlife Cruise |
| `exit-glacier.png` | Exit Glacier guide + Exit Glacier Tour |
| `seward-scenic.png` | Seward Scenic Tour |
| `sealife-center.png` | Alaska SeaLife Center Tour |
| `dog-sled.png` | Dog Sled Experience |
| `fishing.png` | Fishing Excursions |
| `anchorage-transfer.png` | Anchorage Transfer + transfer guide |
| `whittier-comparison.png` | Seward vs Whittier |
| `real-alaska.png` | Real Alaska Tour |
| `intro.png` | Homepage intro section |
| `things.png` | Things To Do hero |
| `faq.png` | FAQ hero |
| `planner.png` | Cruise planner hero |
| `enquire.png` | Enquire hero |
| `schedule.png` | Cruise schedule hero |
| `best-time.png` | Best time to visit hero |

## After renaming files

If you use **new filenames**, update the `IMG` dict in `scripts/build-seward-site.py`, then run:

```bash
python3 scripts/build-seward-site.py
```

## Preview

```bash
python3 -m http.server 8904
```

Open `http://localhost:8904/` (port 8903 may be used by another project).
