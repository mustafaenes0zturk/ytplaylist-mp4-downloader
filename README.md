# Video Downloader (YouTube Playlist) – En Yüksek Kalite

Bu küçük araç, verdiğin **YouTube playlist linkindeki** tüm videoları **mümkün olan en yüksek kalitede** indirir:

- **En yüksek kalite**: `bestvideo + bestaudio` indirir ve **ffmpeg** ile birleştirir.
- **Çıktı formatı**: **MP4** (mp4 video + m4a ses seçilerek birleştirilir).

> Not: YouTube indirmeleri ülke yasaları ve platform şartları kapsamında olabilir. Sadece izinli/kişisel kullanım için kullan.

## Kurulum (Windows)

### 1) Python
- Python 3.10+ önerilir.

### 2) ffmpeg (Önerilir – en yüksek kalite için şart)
FFmpeg yoksa genelde “tek dosya best” indirir, ama çoğu zaman **en yüksek kalite** için video+ses birleştirme gerekir.

- Winget ile:

```bash
winget install Gyan.FFmpeg
```

Alternatif: FFmpeg’i indirip `ffmpeg.exe` PATH’e ekleyebilirsin.

### 3) Paketler

```bash
python -m pip install -r requirements.txt
```

## Kullanım

Playlist indir:

```bash
python playlist_downloader.py "PLAYLIST_URL"
```

Klasör belirt:

```bash
python playlist_downloader.py "PLAYLIST_URL" -o "D:\Videolar\Playlist1"
```

Altyazı da indir (varsa indirir, mümkünse gömer):

```bash
python playlist_downloader.py "PLAYLIST_URL" --subtitles
```

## Çıktı Adlandırma

Dosyalar şöyle kaydedilir:

`001 - Video Basligi [VIDEO_ID].mp4`

## Sorun Giderme

- **ffmpeg bulunamadı uyarısı**: FFmpeg kur ve terminali yeniden aç.
- **Bazı videolar atlanıyor**: Script `ignoreerrors` ile devam eder; playlist içinde erişilemeyen/yaş kısıtlı videolar olabilir.

