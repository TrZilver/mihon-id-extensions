# mihon-id-extensions

Extension sources untuk **Mihon** dan **Aniyomi** (fork dari [keiyoushi/extensions-source](https://github.com/keiyoushi/extensions-source), lisensi Apache 2.0) yang fokus ke **sumber komik/manga/manhwa berbahasa Indonesia**.

96 source, contoh: KomikIndo (.sh/.click), MangaSusu, KomikTap, Komiku, KomikStation, KomikZoid, Shinigami, KomikManga, Mangacan, dan banyak lagi.

## Install di Mihon / Aniyomi

Tambahkan repo ini:

```
https://raw.githubusercontent.com/TrZilver/mihon-id-extensions/main/repo/index.min.json
```

Mihon/Aniyomi → **Browse** → **Extensions** → **Repo** → **Add**.

## Build lokal

Butuh JDK 17+ dan Android SDK (compileSdk 37).

```bash
export ANDROID_HOME=~/android-sdk
./gradlew assembleRelease            # build semua APK
python3 scripts/publish-repo.py      # hasilkan repo/index.min.json + apk/
```

## Struktur

- `src/id/*` — satu folder per source (nama, versionCode, baseUrl, parser Kotlin)
- `core`, `lib`, `lib-multisrc` — library bersama (injekt, OkHttp, tema)
- `gradle/build-logic` — Gradle plugin build extension
- `scripts/publish-repo.py` — kemas APK + metadata jadi `repo/`

## Nambah source baru

1. Copy source yang mirip (mis. `src/id/komikindo`), ganti nama package & `keiyoushi { name = ..., baseUrl = ... }` di `build.gradle.kts`
2. Tulis parser `MangaParser` (popular/latest/search/detail/chapter list/page images)
3. `./gradlew :src:id:<namamu>:assembleRelease`

## License

Apache 2.0. Copyright keiyoushi contributors.

## Disclaimer

Tidak berafiliasi dengan provider konten, Mihon/Tachiyomi, atau Aniyomi.