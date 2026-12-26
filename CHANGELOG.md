# Changelog

This file records all notable changes to xjyutping, the Python package. Its
format follows [Keep a Changelog 1.1.0](https://keepachangelog.com/en/1.1.0/)
and its versions follow
[Semantic Versioning 2.0.0](https://semver.org/spec/v2.0.0.html) (SemVer).

This package is the Python port of the LaTeX package
[xjyutping](https://github.com/Beyond3345/xjyutping-tex), which has its own
version numbers and its own changelog. Beyond the LaTeX releases, that
changelog holds the full history of how both packages were built, including
the review rounds whose results this package inherits through the shared
data. This file, on the other hand, has the Python releases and the handover
notes for the Python side.

The version number is written in three places, which are `version` in
`pyproject.toml`, `__version__` in `src/xjyutping/__init__.py` and
`README.md`. The test `test_version` checks that the first two agree. For
every release we update all three and add an entry to Part I. Once the
release reaches `main`, the workflow `.github/workflows/workflow.yml` runs the
tests and, since PyPI does not have that version yet, builds the package and
publishes it to PyPI through trusted publishing.

---

# Part I: Releases

## [Unreleased]

### Added

- A character standing alone can now take its reading from the one or two
  characters before it, or from the start of the run, and not only from those
  after it. The rules are in the new
  file `data/prev.tsv`. Rules by the characters after it come first. So 到 is
  dou2 "manage to" in 買到 and 諗到 but dou3 in 嚟到, 咁 is gam2 after an
  adverb (慢慢咁) and at the start of a sentence, and 只 is zek3 after a
  number.
- words.hk (粵典) is a source of the build. It adds 394 words.

### Changed

- About 960 rules by the characters after a character (368 before) and 380 by
  those before it, for 咁, 到, 上, 下, 為, 當, 請, 成, 使, 吓, 只, 着 and other
  characters. They were written from the errors in fresh transcripts and in
  the tuning half of HKCanCor. On 1 360 characters with more than one
  reading, drawn at random and kept sealed, the errors fell from 39 to 27. On
  the held-out half of HKCanCor they fell from 1 318 to 1 143 of 72 250
  characters, leaving out particles the corpus spells by convention.
- 只 for 隻 is zek3 in traditional text too (三只貓); 只 "only" stays zi2.
- The classifier 位 is wai2 (兩位), as in all of HKCanCor. The judges of the
  test sentences were split between wai2 and wai6.
- About 250 readings of words, after comparing the list with words.hk, such as
  寧願 jyun2, 打聽 ting3 and 軍隊 deoi2, and older shapes of characters (眞, 敎,
  靑) that now find the words spelt with the usual ones.
- More rules and about 200 word readings, after comparing the package with the
  example sentences of the full words.hk data (used as a test only, its text is
  not included). 房 alone is fong2 and 位 wai2; 樓, 片, 種, 魚 and others follow
  their neighbours. On the held-out half of HKCanCor the errors fell further,
  from 1 143 to 1 091. On words.hk entries kept out of the tuning they fell
  from 1 824 to 1 647 of 134 191 characters.

## [2.1.0] - 2026-12-23

### Added

- `get_initial` and `get_initials` take `lazy` and `script`, as the other
  methods do.
- A command line, `python -m xjyutping`, which converts its arguments or
  standard input, line by line.
- `Jyutping(linebreak=True)`, for lyrics and lists: a line break ends a run,
  so no word is looked up across two lines.
- A `py.typed` marker, so type checkers use the annotations of the package.

### Fixed

- A variation selector (U+FE00 to U+FE0F, U+E0100 to U+E01EF) inside a word
  split it, so 銀 with a selector before 行 read *haang4*.
- With `script='auto'`, two carriage returns did not separate paragraphs.
- `get_jyutping` and `get_jyutpings` gave an invisible character (a zero-width
  space, a variation selector) between or after Chinese characters a piece of
  its own, which showed as a double splitter. `annotate` still lists it.
- Kangxi radicals (U+2F08 for 人) and compatibility ideographs that stand for a
  simplified character missed its words and rules: in simplified text U+2FA5
  for 里 read *lei5* instead of leoi5.
- 呢趟 "this trip" is ni1 tong3, and 咁呢 and 咁又 are gam2 ne1 and gam2 jau6.
- 行 "shop, firm" is hong2 in 金行, 錶行, 手錶行, 鐘錶行, 米行, 布行, 五金行,
  地產行, 電器行, 樂器行, 唱片行, 典當行 and 中資行, which were read haang4,
  and in 糧行, which was hong4 (words.hk; 車行 and 藥行 were right before).
  花行, 魚行, 書行 and 水果行 stay haang4: in transcripts of speech 行 after
  these is nearly always "walk".
- 將 "general" is zoeng3 in 上將 and 中將 after a rank, a measure word or a verb
  (海軍上將, 五虎上將, 一員上將, 做上將, 陸軍中將), and 鎮長 is zan3 zoeng2
  (CC-CEDICT readings). 上將 and 中將 themselves are not words of the list,
  since 歷史上將 and 過程中將 "will, in" are as common, so on their own they
  are still read zoeng1.
- 呢頂 "this" (帽, 轎) is ni1, and the measure word 頂 is deng2 before 轎, 草帽,
  竹帽, 綠帽, 烏紗帽, 皇冠 and 紫金冠. 呢頂唔順, 呢頂住 and 呢頂多 keep ne1 ding2.
- 樹 is syu6 "tree" in 路邊樹, 池邊樹, 湖邊樹 and 溪邊樹, which were read as
  邊樹 "where" (syu3).
- 零 "and some" is leng4 after 十 to 九十 (十零個, 三十零歲) and in 廿零歲,
  卅零歲, 百零歲, 百零萬 and 個零月, as in 百零蚊 (HKCanCor; it has ling4 in
  十零度). 零歲 "aged nought" and 三百零五 stay ling4.
- 房門 fong2 mun4, 冚被 kam2 pei5, 喪志 song3 zi3, 什錦 zaap6 gam2, 撥扇 put3
  sin3, 欖核 laam2 wat6, 揸咪 zaa1 mai1 and 疋布 pat1 bou3, each from a source.

### Changed

- The tests run on Python 3.8, the oldest version supported, as well as on
  the newest before a release is published.
- `pytest` tests the checkout even if another xjyutping is installed; the
  tests need pytest 7 or later.
- The README says that a single character's reading set with `set_jyutping`
  belongs to the character as typed, and that syllables are not checked.

## [2.0.1] - 2026-12-09

### Fixed

- AA地 "somewhat A" (熱熱地 jit6 jit2 dei2, 凍凍地 dung3 dung2 dei2): the
  second A takes tone 2 unless it is tone 1 or 2, and 地 is dei2, for 62
  common adjectives and every such word of the sources (teachers'
  corrections of 2026-12-07).
- 著西裝 zoek3, 上 before 晒 soeng5 (上晒堂), 樂而忘返 faan2.
- `set_jyutping` with a word that contains a character missing from the
  data did nothing; such a character now takes its syllable in the word.
- `lazy='all'` turned -ng and -k into -n and -t after every vowel (星
  *sin1*, 東 *dun1*); it now does so only after aa, a, o and oe.
- The rule for the particle 呢 *ne1* before 只不過 never applied (data).
- Kangxi radicals (⼈) and compatibility ideographs (U+F900…) had no
  reading; they are read as the characters they stand for.
- A zero-width space, joiner or byte-order mark inside a word split it.
- In simplified text, `get_jyutpings` listed the other readings of the
  character as typed (后) instead of the one it is read as (後).
- The package description no longer says traditional text only.

## [2.0.0] - 2026-11-11

### Added

- The `lazy` option for lazy sounds (懶音), as in xjyutping-tex: `Jyutping(lazy=True)`
  turns n- into l-, drops ng-, drops the w of gw- and kw- before o and turns
  syllabic ng into m (我國 *o5 gok3*); `lazy='all'` also turns final -ng into
  -n and -k into -t (講 *gon2*). `get_jyutping`, `get_jyutpings`, `annotate`
  and `segment` take `lazy=` to override it for one call. Readings set with
  `set_jyutping` are left alone. Off by default.
- Simplified characters. The `script` option, `'auto'` (default),
  `'simplified'` or `'traditional'`, can be set for an instance or for one
  call, like `lazy`. Each simplified character is looked up as the
  traditional character it is read as, with a table of about 2,700 simplified
  spellings of words and a few rules for characters standing alone (只 after
  a number is *zek3*); the output keeps the characters as typed. `'auto'`
  counts the simplified-only and the traditional-only characters of each
  paragraph, and a paragraph without either follows the whole text, then
  traditional. The new method `detect_script` returns what it finds. The
  data is in the new files `simp.tsv`, `trad.tsv`, `simp_words.tsv`,
  `simp_next.tsv` and `simp_prev.tsv`, which `tools/build-data.py` of
  xjyutping-tex writes like the others. On the corpora turned into
  simplified characters, 95.89% of the characters are read correctly, against
  95.90% for the same text in traditional characters.
- A word set with `set_jyutping` is found in both scripts.

### Changed

- The simplified-only characters (们, 这) left `chars.tsv`. In traditional
  text they are now read as the character they stand for, so 馬来西亞, with a
  stray 来, is the word *maa5 loi4 sai1 aa3*. Of 46,028 traditional texts of
  the corpora, 4 are read differently from 1.3.3, all for this reason.

### Fixed

- 口吃 reads *hau2 gat1*; 吃屎 and 堂吃 read *hek3*. 會戰 reads *wui6 zin3*,
  締結 *dai3 git3* and 腌肉 *jip3 juk6*.
- Simplified input was checked in a judged round on real simplified text
  (r6: 375 characters of WenetSpeech-Yue transcripts and Chinese Wikipedia,
  two judges and a third where they differed). Where simplified mode and the
  old route (convert to traditional, then read) differ, simplified mode is
  right on 89% of the spoken and 96% of the written items, the old route on
  18% and 38%. The round's findings are in the data: aliases for usual words
  that a fold would lose (精致, 宣布, 体系), 折叠 as 摺疊, 札记 as 札記, rules
  for 铺 as a verb, for 呢只 and for 只 before verbs.

## [1.3.3] - 2026-11-08

### Fixed

- The data of xjyutping-tex 1.5.4: 吃飯 is *hek3 faan6* (我哋去吃飯). It was
  *jaak3 faan6*, since 吃 is a variant of 喫 and rime reads the word 喫飯 with
  the colloquial *jaak3*, which 喫飯 keeps. No text of the corpora with
  Jyutping holds 吃, so the scores are unchanged.
- `test_corpus_tuned_readings` checks 吃飯 and 喫飯.

## [1.3.2] - 2026-11-03

### Fixed

- The data of xjyutping-tex 1.5.3, with the readings that a teacher corrected
  in xjyutping-Tool (see Section 12 of that package's changelog):
  - 袋 standing alone is *doi2* "bag" (冇帶袋), while the verb (袋住, 袋錢) and
    the measure word (一袋米) keep *doi6*.
  - 女 standing alone is *neoi2* "daughter" at the end of a run and before a
    particle, a verb, a pronoun or a number (我個女三歲, 我有一個三歲嘅女), while
    before a noun it stays *neoi5* "female" (女同事).
  - 購物袋 *doi2*, 越南河 *ho2* and 涼茶舖 *pou2* are words.
- `test_corpus_tuned_readings` checks the new readings.

## [1.3.1] - 2026-10-02

### Fixed

- The data of xjyutping-tex 1.5.1, which corrects the readings found wrong
  in the last judged round of 1.5.0, such as 難為 *naan4 wai4*, 掌櫃 *gwai6*,
  喺呢個情況下 *haa6*, 當佢係 *dong3* "treat as" and 平 *peng4* "cheap" after
  a degree word or before a particle (好平, 平啦), while names that end in 平
  (蔣平) keep *ping4*.
- The README's example of a guessed reading is now 佢當我細路, since 佢當我係朋友
  is read right without help.
- `test_corpus_tuned_readings` checks the new readings.
- The parity test builds the brackets of a guessed reading from the readings
  other than the one chosen, as the corrected `debug` log of xjyutping-tex
  1.5.1 does, and `tests/parity_expected.txt` was regenerated with both
  engines.

## [1.3.0] - 2026-10-02

### Added

- Word frequencies. `words.tsv` and `chars.tsv` carry a cost, and where two
  ways of splitting a run have as many words and single characters, the one
  of least total cost (the more common words) wins, rather than the one with
  the longer final word (步行|街, not 步|行街). A word set with `set_jyutping`
  has cost 0, so it wins such a tie.
- `next.tsv`, the reading of a character standing alone before the one or
  two characters given, which `segment` checks before the run-final reading
  and the default. It holds the demonstrative 呢 and 哩 before a classifier
  (呢間 *ni1*) and 咁 *gam2* before a particle or a pronoun.
- `test_corpus_tuned_readings` and `test_frequency_tie_break`.

### Changed

- The data of xjyutping-tex 1.5.0, tuned on HKCanCor, CantoMap, SpiCE,
  WenetSpeech-Yue, MagicHub and the Cantonese Wikipedia. The particles follow
  present-day Hong Kong usage (呢 alone *ne1*, 咯 *lo3*, 哦 *o6*, 你做乜啊
  *aa3*), characters that are mostly read otherwise alone have new defaults
  (重 *zung6*, 下 *haa5*, 名 *meng2*), and about 200 words were corrected or
  added.
- `tests/parity_expected.txt` was regenerated from xjyutping-tex 1.5.0.

Overall, the share of the characters of the held-out half of HKCanCor that
the package reads correctly rises from 94.0% to 95.6%, and the share of the
particles of CantoMap from 79.0% to 97.5%.

## [1.2.0] - 2026-09-29

### Added

- The data of xjyutping-tex 1.4.0, which learns from ToJyutping (version
  3.2.0, by CanCLID, BSD-2-Clause). Where rime-cantonese gives a word several
  readings, the package now takes the one that ToJyutping chooses, such as 公園
  *gung1 jyun2*, 郵局 *jau4 guk2* and 請假 *ceng2 gaa3*, and 494 words of
  ToJyutping that rime lacks are added.
- `test_tojyutping_readings`, which checks 揾, 都會, 呢就, the new particle
  defaults and the words that ToJyutping decides.
- The README reports the accuracy measured against the Hong Kong Cantonese
  Corpus (HKCanCor), and `LICENSE` reproduces the BSD notice of ToJyutping.

### Changed

- The particles 囖, 嚹, 㗎 and 嘞 now default to *lo1*, *laa3*, *gaa3* and
  *laak3*.
- `tests/parity_expected.txt` was regenerated from xjyutping-tex 1.4.0, with
  two changed readings, 價錢 *cin4* and 便宜 *pin4 ji2*.

### Fixed

- 揾 now reads *wan2* (it is used for 搵), 都會 in 我哋都會去 reads *dou1 wui5*
  while 大都會 keeps *wui6*, and 係呢 reads *hai6 ne1*.

Overall, the share of the characters of HKCanCor that the package reads
correctly rises from 92.1% to 94.1%.

## [1.1.0] - 2026-09-28

### Added

- More vocabulary, from the data of xjyutping-tex 1.2.0. Specifically, the
  data now includes,
  - 2,291 words from CC-Canto and the Cantonese readings of CC-CEDICT, as
    distributed with Jyut Dictionary, which are added only where they change
    a reading and pass consistency checks against rime-cantonese (480 more
    were excluded by hand), and
  - 640 characters that the other sources lack, with readings from the book
    data of 粵音資料集叢 (jyutnet/cantonese-books-data, by 石見田).

  While nothing got worse on the corpora audited earlier, 24 readings
  improved and 3 changed neutrally on new test sentences (see the LaTeX
  package's changelog, Part II, Section 7.4).
- `test_added_vocabulary`, which checks new words, the words that must not
  capture their neighbours, the two hand fixes and a book character.
- A README section, "Acknowledgements and attributions", which covers,
  - the inspiration, [xpinyin](https://github.com/lxneng/xpinyin) by Eric Lo
    ([lxneng](https://lxneng.com)), whose API this package follows,
  - Visual Jyutping and the Visual Cantonese Fonts, which inspired the
    `fancy` and `discord` styles, and
  - every data source (LSHK, rime-cantonese, 粵音資料集叢, OpenCC and Jyut
    Dictionary with CC-Canto, the CC-CEDICT readings and CC-CEDICT).
- This `CHANGELOG.md` and a `.gitignore`. Up to 1.0.0 both packages shared
  one changelog in the folder that held them, and that history is kept in
  the changelog of xjyutping-tex.

### Changed

- The readings now follow xjyutping-tex 1.2.0. Examples of the changed
  readings are 機長 zoeng2, 營業額 ngaak2, 自由行 hang4, 研討會 wui2,
  消防隊 deoi2, 冠狀病毒 gun1 and 智能卡 kaat1. Further, 化合物 is now read
  faa3 hap6 mat6 and 會否 wui5 fau2.
- The data files in `src/xjyutping/data/` are now licensed under
  CC BY-SA 4.0, whereas before this they carried CC BY 4.0. This is due to
  the added word lists, which are under CC BY-SA 3.0, a share-alike licence.
  `LICENSE` lists every source, and the code stays under the MIT licence.
- `tests/parity.tex` now compiles with XeLaTeX or LuaLaTeX.
- `tests/parity_expected.txt` was regenerated from xjyutping-tex 1.2.0. Only
  one line changed, since 隨着 is now one word, with the same readings.
- The README is shorter, covers installing from PyPI or GitHub and links to
  the LaTeX package's repository. The PyPI summary is now "Convert
  Traditional Chinese text to Cantonese Jyutping (粵拼), with pronunciation
  chosen from context".
- We prepared the packaging for PyPI. `pyproject.toml` declares the licence
  as the SPDX expression `MIT AND CC-BY-SA-4.0` with `license-files`, and
  since this follows PEP 639, building the package needs setuptools 77 or
  later. It also has keywords, classifiers and the project URLs (for the
  repository, issues, changelog and the LaTeX package). `MANIFEST.in` adds
  `CHANGELOG.md` and the parity files to the sdist, and the sdist and wheel
  pass `twine check`.

## [1.0.0] - 2026-09-28

### Added

- The first release of the Python package `xjyutping`, which ports the LaTeX
  package to Python with the API of
  [xpinyin](https://github.com/lxneng/xpinyin). It needs Python 3.8 or later
  and has no dependencies. The class `Jyutping(data_dir=None)` has the
  methods,
  - `get_jyutping(chars, splitter='-', tone_marks='numbers', convert='lower')`,
  - `get_jyutpings(chars, splitter, tone_marks, convert, n=10)`, which gives
    the reading in context first and then the other readings,
  - `annotate(text, tone_marks)`, which gives one `(char, reading or None)`
    pair per input character,
  - `segment(text)`, which gives `Segment(text, readings, type)` with the
    types w/u/m/s of the TeX debug log,
  - `set_jyutping(text, reading)`, the equivalent of `\setjyutping`,
  - `get_initial(char, full=False)`,
  - `get_initials(chars, splitter, full)` and
  - the static methods `decode_jyutping` and `convert_jyutping`.
- The tone styles `'numbers'` (the default), `None`, `'fancy'` and
  `'discord'`. The last two use the exact code points of the web and Discord
  tone maps of Visual Jyutping, which are ˉ¹ ˊ² ˗₃ ˎ₄ ˏ₅ ˍ₆ and
  ˉ¹ ⸍² -₃ ⸜₄ ⸝₅ ˍ₆ respectively.
- The package gives the same readings as xjyutping-tex 1.1.0, since it uses
  the same data (`src/xjyutping/data/*.tsv`, generated by that package's
  `tools/build-data.py`) and the same run splitting, segmentation, variant
  folding, run-final readings and user overrides.
- 38 pytest tests, including a parity test against a frozen TeX debug log
  (`tests/parity.tex`, `parity_corpus.txt` and `parity_expected.txt`). The
  log holds 109 runs, with no mismatches.
- The code is under the MIT licence, while the data carried CC BY 4.0 (LSHK
  and rime-cantonese) and Apache-2.0 (OpenCC).

---

# Part II: Handover notes

## 0. Start here

The table below lists where things are.

| Path | What it is |
| --- | --- |
| `src/xjyutping/__init__.py` | The whole package: `Jyutping`, `Segment`, `TONE_MARKS`. |
| `src/xjyutping/data/*.tsv` | Generated data (see below); never edit by hand. |
| `tests/test_xjyutping.py` | pytest suite (40 tests). |
| `tests/parity_corpus.txt`, `parity_expected.txt`, `parity.tex` | The parity test with the LaTeX package: the corpus, the frozen TeX debug log, and the document that regenerates the log. |
| `pyproject.toml`, `MANIFEST.in` | Packaging (setuptools; the TSV files are package data; the sdist includes the parity files). |
| `README.md`, `LICENSE`, `CHANGELOG.md` | Documentation, licences (code MIT, data CC BY-SA 4.0), this file. |

The data is generated by `tools/build-data.py` in
[xjyutping-tex](https://github.com/Beyond3345/xjyutping-tex), together with
the LaTeX package's `.def` files. The script writes the data here when this
repository sits next to xjyutping-tex, or when it is run with
`--py-data DIR`. The files are,

- `chars.tsv`, which gives each character with its default reading, its
  other readings, a polyphone flag and (since 1.3.0) its cost,
- `finals.tsv`, which gives the reading at the end of a run,
- `next.tsv` (since 1.3.0), which gives the reading of a character standing
  alone before the one or two characters that follow it in the pattern,
- `variants.tsv`, which maps each variant to its canonical character and
- `words.tsv`, which gives each word with its readings and (since 1.3.0) its
  cost.

That repository's README and changelog describe the sources and every rule
for choosing readings.

Any change must keep these invariants.

1. The port must give the same readings as the LaTeX package.
   `test_parity_with_tex_package` compares every segment, reading and type of
   `tests/parity_corpus.txt` with the LaTeX package's debug log. When the
   data or the segmentation changes on purpose, regenerate
   `parity_expected.txt` with these steps,
   1. Compile `tests/parity.tex` with
      `TEXINPUTS=<xjyutping-tex>: LUAINPUTS=<xjyutping-tex>:` and
      `max_print_line=10000`
   2. Copy the `xjyutping>` lines into `parity_expected.txt`
   3. Check the diff by hand
2. Reading fixes belong in xjyutping-tex's `tools/build-data.py`, never in
   the TSV files or the code.
3. The algorithm mirrors the TeX package (Section 2), so a change on one side
   needs the same change on the other.
4. The code must stay compatible with Python 3.8. Hence it must not use
   `match`, `X | Y` unions evaluated at runtime or the string methods added
   in Python 3.9 and later.
5. Versions follow SemVer, which here means raising,
   - MAJOR for an incompatible change of the API (a method, argument or
     return value),
   - MINOR for a backward-compatible feature or for new vocabulary (as in
     1.1.0) and
   - PATCH for bug fixes and reading corrections.

To install the package and run the tests, use,

```bash
python3 -m pip install --upgrade pip && pip install -e '.[test]' && pytest tests
```

To run the tests without installing the package, use
`PYTHONPATH=src python3 -m pytest tests` instead. All tests must pass,
including `test_parity_with_tex_package`. To check a release, build the sdist
and wheel and run the tests from the extracted sdist.

## 1. How the port was built (with xjyutping-tex 1.1.0)

An agent wrote the port against a frozen copy of the LaTeX package 1.0.0. It
took the API of xpinyin and reproduced the algorithm of the LaTeX package,
specifically its runs, its segmentation by dynamic programming, its word and
character lookup and its user settings. The parity with TeX was then checked
on a 668-character corpus, which gave 0 mismatches.

Three independent reviewers then checked the port, each from one of these
angles,

- the reading parity with TeX, on a new 1 021-character corpus, where 119
  runs were compared line for line,
- the API, packaging and documentation, where the README examples were run
  as doctests and the contents of the wheel and the sdist were checked, and
- the edge cases and tone styles.

Every finding was reproduced before it was fixed. The porting agent's own 35
tests had all passed.

- P-1 (reported by all three reviewers). A lone carriage return (CR) was not
  counted as a line end, so `'\r\r'`, which TeX reads as a blank line, did
  not end a run, and this changed the segmentation and the run-final reading
  of 呢. `_runs` now counts `\n`, and `\r` not followed by `\n`, as line
  ends. The test `test_runs_cr_line_ends` covers this, with expected values
  taken from a TeX log.
- P-2. The sdist lacked the parity files, so its own test suite failed, with
  FileNotFoundError in 2 tests. `MANIFEST.in` now includes `tests/*.txt` and
  `*.tex`.
- P-3. The editable install in the README failed with pip 21.2.4, since
  editable installs need pip 21.3 or later. Hence the README now upgrades pip
  first.
- P-4. `license = {text = "MIT"}` in `pyproject.toml` triggered a setuptools
  deprecation that becomes a build error after 2027-02-18. The line was
  removed, and `License-File` and the classifier remain.
- P-5. The run-final example in the README showed a word-list entry instead
  of the run-final rule, so it was replaced with 呢張床好平，好麻煩呢？
- P-6. `set_jyutping` on a character missing from the data did nothing,
  while TeX reads such a character without context and with type `u`. Such
  a character is now its own run of type `u`, and the test
  `test_set_jyutping_char_not_in_data` covers this.
- P-7. `set_jyutping` rejected whitespace that `\setjyutping` ignores. It
  now strips spaces, tabs, CR and line feeds (LF), and the test
  `test_set_jyutping_ignores_spaces` covers this.

On the development Mac (Python 3.9), `Jyutping()` takes about 0.08 s and
`annotate` on 10 000 characters takes about 0.02 s.

## 2. How the port maps to the LaTeX package

| TeX (`xjyutping.sty`) | Python (`src/xjyutping/__init__.py`) |
| --- | --- |
| a character is Chinese iff `\xjp@c@<char>` exists | `c in self._chars` |
| runs: spaces and single line breaks between characters continue a run; `\par`/blank line ends it | `_runs` (ASCII space, tab, CR, LF; two line ends end the run; U+3000 ends it) |
| `\__xjyutping_flush:` (DP, 100000 per segment + 1 per single in `\xjp@cost@`, then the sum of `\xjp@k@` costs in `\xjp@lm@` since 1.5.0, `<=` so a full tie goes to the longer final word; bound `\xjp@e@` raw or canonical) | `_segment_run` (the same two values as a tuple; costs from `words.tsv` and `chars.tsv`; bound `_longest`, computed from `words.tsv` at load) |
| `\__xjyutping_emit:nn` word: raw key, else canonical; type `u` if `\xjp@uw@` | same, `self._user_words` |
| `\__xjyutping_lookup:nn` single: user, then `\xjp@f@` at run end, then default; type m/s from `\xjp@m@`; then `\__xjyutping_next:n` overrides a non-user reading from `\xjp@x@` (since 1.5.0) | same (`_user_chars`, `_next`, `_finals`, polyphone flag in `chars.tsv`) |
| `\__xjyutping_set:nnn` / `\__xjyutping_set_word:nn` | `set_jyutping` (raw and canonical keys, longest bound) |
| `debug` log `銀ngan4:w…` | `segment()` |

Beyond this mapping, the port differs from the TeX package by design in the
following ways.

- Since Python has no markup, the port has nothing like the command table,
  footnote runs, `\xjyutping` manual readings or plain mode. Therefore the
  parity corpus has TeX's commands resolved into the runs that TeX makes of
  them.
- `chars.tsv` lists the other readings of every character, not only of
  flagged polyphones, for use by `get_jyutpings`.
- `Segment` has no field for the other readings. The parity test reads them
  from `_chars`, while users get them through `get_jyutpings`.
- `get_jyutping` drops whitespace between Chinese characters, including
  U+3000, although U+3000 ends a run for segmentation.

## 3. Version 1.1.0

This version changed only the data and the documentation.

- The build of xjyutping-tex 1.2.0 copied its data into this package, with
  640 more characters, 2 291 more words and the two hand fixes.
- The parity file was regenerated with both TeX engines, and the two agree.
- `test_added_vocabulary` was added, and the README examples still run
  unchanged (24 doctests). Since `python -m doctest README.md` counts the
  closing code fence as expected output, strip the fences first and run the
  doctests with,

  ```bash
  PYTHONPATH=src python3 -c "import doctest,re; t=re.sub(r'(?m)^\x60{3}.*$','',open('README.md',encoding='utf8').read()); r=doctest.DocTestRunner(optionflags=doctest.NORMALIZE_WHITESPACE); r.run(doctest.DocTestParser().get_doctest(t,{},'README','README.md',0)); print(r.summarize())"
  ```
- The code did not change.
- To release to PyPI, run the commands below (the name `xjyutping` was free
  on 2026-09-28),

  ```bash
  python3 -m pip install --upgrade build twine
  python3 -m build
  python3 -m twine check dist/*
  python3 -m twine upload dist/*
  ```

  We built the 1.1.0 wheel and sdist this way and checked them.
  `twine check` passes, the wheel installs into a clean virtual environment
  and the 39 tests pass from the extracted sdist. `twine upload` asks for a
  PyPI API token, with the user name `__token__`. If in doubt, upload to
  TestPyPI first with `--repository testpypi`.

## 4. Version 1.2.0

This version changed the data, one test and the documentation, while the
code did not change.

- The build of xjyutping-tex 1.4.0 copied its data into this package.
  Specifically, ToJyutping chooses between the readings that rime gives a
  word (463 words) and adds 494 words, four particles have new defaults, and
  揾, 都會 and 係呢 are fixed. The LaTeX package's changelog, Part II,
  Section 9, describes how these choices were made and tested.
- The parity file was regenerated with both TeX engines, which agree.
- `test_tojyutping_readings` was added, so the suite now has 40 tests, and
  the 24 README examples still run unchanged.
- Measured against the 161 045 characters of HKCanCor, this package now reads
  94.08% of the characters correctly, against 92.09% for 1.1.0 and 92.78%
  for ToJyutping 3.2.0. The package gives the same readings as the LaTeX
  package, so the measurement applies to both.

## 5. Version 1.3.0

This version changed the segmentation for the first time since 1.0.0, so
both the data and the code changed.

- `_segment_run` keeps two values per position, the count of 100 000 per
  segment plus 1 per single character as before, and the sum of the costs
  of its words and single characters, and compares the two in order (`<=`
  on tuples, so that a full tie still goes to the longer final word). This
  matches `\xjp@cost@<i>` and `\xjp@lm@<i>` in `xjyutping.sty`. The cost of
  a word comes from the third column of `words.tsv`, that of a character from
  the fifth column of `chars.tsv`, and data without these columns gives cost
  0, which reproduces the old behaviour.
- A single character then looks up `next.tsv` with the three and then the two
  characters starting at it, by spelling and then by canonical spelling,
  before `finals.tsv` and its default. A character set with `set_jyutping`
  skips this, as in the LaTeX package.
- `set_jyutping` gives a word cost 0.
- The LaTeX package's changelog, Part II, Section 10, describes how the data
  was tuned and measured, and `jyutData/eval` of the workspace holds the
  scripts. The parity test was regenerated and the LaTeX package was checked
  against this package on 405 561 segments (704 484 characters) of all the
  corpora.

## 6. Version 1.3.1

This version only changes the data, which comes from xjyutping-tex 1.5.1,
and the parity test; the code of the package is that of 1.3.0. The LaTeX package's changelog, Part II, Section
11, describes how the errors of the last judged round were examined, which
changes were kept and which were reverted because they lost on another
corpus. On a fifth round of new sentences, kept out of all tuning, the
reading of xjyutping was judged right in 95.3% of the characters on which
the systems disagree, against 94.9% for 1.3.0 and 60.7% for ToJyutping.

## 7. Open issues

- Readings that need more context than a word list gives, such as
  為 wai4/wai6, 當 dong1/dong3 and the tone of a particle in a question,
  stay wrong until a user sets them. The LaTeX package's changelog, Part II,
  Sections 10.8 and 11.5, lists what remains after its 1.5.0 and 1.5.1.
- The licence of the book characters is still an open question, since the
  640 characters from 粵音資料集叢 come from data published without a
  licence statement (see `LICENSE` and the LaTeX package's changelog,
  Section 7.4).
