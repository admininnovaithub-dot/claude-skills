---
name: post-package
description: Build a ready-to-share social post package (real numbers, 3 branded 1080x1350 images, one Facebook+LinkedIn English post). Use when work finishes that is worth sharing: feature, release, lesson, real usage numbers. Draft only, never publish.
metadata:
  version: 1.0.0
  status: active
---

# Post package (draft only)

For a meaningful result only (big feature, release, useful lesson, real numbers). Skip small or trivial work. For idea lists use the `/post` command instead.

## Steps
1. **Facts:** collect real numbers read-only (database counts, store stats, git log). No guessing. Where a number is missing write `[number]`. No fake users, revenue or testimonials.
2. **Privacy:** no client data, credentials or private code in text or images.
3. **Folder:** `D:\Innova-Content\drafts\<YYYY-MM-DD>-<topic>\` (create it). Check `D:\Innova-Content\IDEAS_HISTORY.md` so the angle and image style are not repeated; add the new entry there.
4. **Images:** write `cards.json`, run `python scripts/make_cards.py cards.json .` (3 PNGs, 1080x1350, project brand colors). Open every PNG and look at it. Fix text overflow or low contrast before moving on. Use different styles per image (stat, headline, list).
5. **Post text** in `post.txt`, one English text for Facebook and LinkedIn:
   - First 2 lines are the hook (both sites cut after about 2 lines).
   - Short paragraphs, simple English, 1-3 emoji at most.
   - End with one question.
   - 4-6 hashtags: 2 broad, 2-3 niche, 1 brand.
6. **Reply to the owner:** the full post text pasted in chat (to copy), then links to the 3 images, and one line on which image is best.
7. Never publish or send. The owner posts it.

## `cards.json` shape
`{"brand":{"bg":"#0B1F3A","fg":"#FFFFFF","accent":"#F5B301","name":"Innova IT Hub"},"cards":[{"style":"stat","title":"1,240","subtitle":"students used the app this month"},{"style":"headline","title":"...","subtitle":"..."},{"style":"list","title":"...","items":["...","...","..."]}]}`

## Mistakes to avoid
- Numbers from memory instead of live data.
- Skipping the visual check of the PNGs.
- More than one post per topic angle already in IDEAS_HISTORY.
