---
layout: page
title: Shelfish privacy policy
permalink: /shelfish/privacy/
# Not live until the partners settle the open review points (who is named, Anthropic retention wording).
published: false
---

# Shelfish privacy policy

Effective [DATE IT GOES LIVE]

## Summary

Shelfish keeps your library on your phone, and we never receive it. There are no accounts, ads or analytics. Only three kinds of information leave your phone:

| What leaves the phone | Where it goes | Why | Kept by us |
| --- | --- | --- | --- |
| A shelf photo, when you ask Shelfish to read one | Our relay server on Cloudflare, then Anthropic’s Claude | To read the titles and authors on the spines | No |
| A random install ID, with each shelf photo | Our relay server | To limit shelf photos per phone per day | The day’s count only |
| Book titles, authors and ISBNs | Open Library and Google Books | To look up books and their covers | No |

Shelfish is made by NerdMelons. Questions go to nerdmelons@gmail.com.

## Your library stays on your phone

Your books, lists, reading history, ratings and notes are stored only in the app on your phone. We have no server copy and no way to see them.

A backup is a file Shelfish makes on your phone. Shelfish then opens Android’s share menu, and you choose where the file goes, for example Google Drive, your Files app or an email. That service’s own privacy terms apply to the copy you send it. We never receive your backups.

Uninstalling Shelfish deletes the library from your phone, along with any backups you haven’t saved elsewhere.

## Camera and shelf photos

Shelfish asks for the camera to scan book barcodes and to photograph your shelves. You can also choose shelf photos from your gallery. Barcodes are read on your phone; only the ISBN number is looked up (see Book lookups).

When you ask Shelfish to read a shelf photo:

1. The app shrinks the photo and sends it to our relay server, which runs on Cloudflare.
2. The relay sends the photo to Anthropic’s Claude, which reads the titles and authors printed on the spines.
3. The list of books comes back to your phone. You review it before anything is saved, and it is saved only on your phone.

Neither the app nor the relay saves your photos. The relay doesn’t log them or Claude’s answers. Anthropic processes the photo under its commercial terms, which do not allow it to train its models on this data. Anthropic keeps such data only for a limited time, as its [privacy policy](https://www.anthropic.com/legal/privacy) describes.

Each photo carries a random install ID that Shelfish makes when it’s installed. It isn’t linked to your name, account, phone number or device ID. The relay uses it only to count each phone’s shelf photos for the day, so that no one can run up costs. The count is cleared once the next day’s counting starts. Reinstalling the app makes a new ID.

Like any website, Cloudflare receives your phone’s internet address when the app connects to the relay. We have not turned on request logging for the relay. Cloudflare’s own handling is described in its [privacy policy](https://www.cloudflare.com/privacypolicy/).

## Book lookups

To identify a book and show its cover, your phone asks two book services directly. It sends only what it needs to look up: an ISBN, or a title and author read from a spine.

- [Open Library](https://openlibrary.org), run by the non-profit Internet Archive. Shelfish asks it first. Its [privacy policy](https://archive.org/about/terms.php) applies.
- [Google Books](https://books.google.com), when Open Library doesn’t find a book, and for some descriptions and covers. [Google’s privacy policy](https://policies.google.com/privacy) applies.

Both services receive your phone’s internet address, as any website does. Each lookup is about one book. Shelfish doesn’t send them your lists, ratings, notes or reading history.

## What we don’t do

- No accounts or sign-in.
- No ads, and no advertising or tracking libraries.
- No analytics or crash reporting.
- No selling or sharing of personal information. We don’t hold any to share.
- No location, contacts or microphone access. The microphone permission is blocked in the app.

## Children

Shelfish is meant for readers aged 13 and over. We don’t knowingly collect personal information from children, and the app collects none from anyone.

## Your choices

You can use Shelfish without shelf photos: barcode scanning and typing a title work too. To remove everything, uninstall the app. The relay’s count for your install ID is cleared once the next day’s counting starts. Since we hold nothing else about you, there is nothing more to delete on our side.

## Changes to this policy

If Shelfish starts handling information differently, we’ll update this page and its date before the change reaches the app.

## Contact

NerdMelons, nerdmelons@gmail.com

