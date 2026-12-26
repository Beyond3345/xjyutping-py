"""Tests for xjyutping, following xpinyin's tests where they make sense."""
import os
import re
import subprocess
import sys
from pathlib import Path

import pytest

import xjyutping
from xjyutping import DATA_DIR, Jyutping, Segment

HERE = Path(__file__).resolve().parent


@pytest.fixture(scope='module')
def jyutping():
    return Jyutping()


def test_version():
    assert re.fullmatch(r'\d+\.\d+\.\d+', xjyutping.__version__)   # Semantic Versioning
    pyproject = HERE.parent / 'pyproject.toml'
    if pyproject.exists():      # a source checkout
        assert 'version = "%s"' % xjyutping.__version__ in pyproject.read_text(encoding='utf8')


def test_data_dir():
    assert Jyutping(str(DATA_DIR)).get_jyutping('香港') == 'hoeng1-gong2'


# --- get_jyutping ------------------------------------------------------------

def test_get_jyutping_with_default_splitter(jyutping):
    assert jyutping.get_jyutping('香港') == 'hoeng1-gong2'


def test_get_jyutping_with_splitter(jyutping):
    assert jyutping.get_jyutping('香港', splitter='') == 'hoeng1gong2'
    assert jyutping.get_jyutping('香港', ' ') == 'hoeng1 gong2'


def test_get_jyutping_mixed_words(jyutping):
    assert jyutping.get_jyutping('Apple發布iOS7', splitter='-') == 'Apple-faat3-bou3-iOS7'


def test_get_jyutping_spaces(jyutping):
    # spaces between Chinese characters are dropped, other text is kept
    assert jyutping.get_jyutping('你好 世界') == 'nei5-hou2-sai3-gaai3'
    assert jyutping.get_jyutping(' 香港 ') == ' -hoeng1-gong2- '


def test_get_jyutping_convert(jyutping):
    assert jyutping.get_jyutping('香港', convert='upper') == 'HOENG1-GONG2'
    assert jyutping.get_jyutping('香港', convert='capitalize') == 'Hoeng1-Gong2'
    with pytest.raises(ValueError):
        jyutping.get_jyutping('香港', convert='title')


def test_tone_marks(jyutping):
    assert jyutping.get_jyutping('香港', tone_marks='numbers') == 'hoeng1-gong2'
    assert jyutping.get_jyutping('香港', tone_marks=None) == 'hoeng-gong'
    assert jyutping.get_jyutping('好行', ' ', tone_marks='fancy') == 'hou\u02ca\u00b2 haang\u02ce\u2084'
    assert jyutping.get_jyutping('好行', ' ', tone_marks='discord') == 'hou\u2e0d\u00b2 haang\u2e1c\u2084'
    with pytest.raises(ValueError):
        jyutping.get_jyutping('香港', tone_marks='marks')
    with pytest.raises(ValueError):
        jyutping.get_jyutping('', tone_marks='marks')


@pytest.mark.parametrize('style, marks', [
    ('fancy', ['\u02c9\u00b9', '\u02ca\u00b2', '\u02d7\u2083', '\u02ce\u2084', '\u02cf\u2085', '\u02cd\u2086']),
    ('discord', ['\u02c9\u00b9', '\u2e0d\u00b2', '-\u2083', '\u2e1c\u2084', '\u2e1d\u2085', '\u02cd\u2086']),
])
def test_decode_jyutping(style, marks):
    assert [Jyutping.decode_jyutping('si%d' % t, style) for t in range(1, 7)] == ['si' + m for m in marks]
    assert Jyutping.decode_jyutping('si', style) == 'si'    # no tone: unchanged
    assert Jyutping.decode_jyutping('si3', None) == 'si'


def test_convert_jyutping():
    assert Jyutping.convert_jyutping('hoeng1', 'upper') == 'HOENG1'
    assert Jyutping.convert_jyutping('HOENG1', 'lower') == 'hoeng1'


# --- context -------------------------------------------------------------

def test_context(jyutping):
    assert jyutping.get_jyutping('銀行') == 'ngan4-hong4'
    assert jyutping.get_jyutping('行路') == 'haang4-lou6'
    assert jyutping.get_jyutping('校長') == 'haau6-zoeng2'
    assert jyutping.get_jyutping('長期') == 'coeng4-kei4'
    assert jyutping.get_jyutping('還有') == 'waan4-jau5'
    assert jyutping.get_jyutping('瞓覺') == 'fan3-gaau3'
    assert jyutping.get_jyutping('中咗') == 'zung3-zo2'


def test_segmentation(jyutping):
    # fewest words, then fewest single characters
    assert [s.text for s in jyutping.segment('學校長大')] == ['學校', '長大']
    assert jyutping.segment('我哋去銀行，佢重未嚟') == [
        Segment('我哋', ['ngo5', 'dei6'], 'w'), Segment('去', ['heoi3'], 's'),
        Segment('銀行', ['ngan4', 'hong4'], 'w'), Segment('佢', ['keoi5'], 's'),
        Segment('重', ['zung6'], 'm'), Segment('未', ['mei6'], 's'),
        Segment('嚟', ['lai4'], 'm')]


def test_run_final_reading(jyutping):
    assert jyutping.annotate('呢張床')[0] == ('呢', 'ni1')
    assert jyutping.annotate('好麻煩呢？')[3] == ('呢', 'ne1')
    assert jyutping.annotate('呢')[0] == ('呢', 'ne1')


def test_added_vocabulary(jyutping):
    # words from CC-Canto and the CC-CEDICT Cantonese readings (1.1.0)
    assert jyutping.get_jyutping('機長廣播', ' ') == 'gei1 zoeng2 gwong2 bo3'
    assert jyutping.get_jyutping('營業額', ' ') == 'jing4 jip6 ngaak2'
    assert jyutping.get_jyutping('自由行旅客', ' ') == 'zi6 jau4 hang4 leoi5 haak3'
    # ... but not where they would take a character from its neighbour
    assert jyutping.get_jyutping('這個方法會否', ' ').endswith('faat3 wui5 fau2')
    assert jyutping.get_jyutping('碳水化合物', ' ') == 'taan3 seoi2 faa3 hap6 mat6'
    # characters that only the books of cantonese-books-data have
    assert jyutping.annotate('鿃') == [('鿃', 'sim2')]


def test_tojyutping_readings(jyutping):
    # 1.2.0: ToJyutping picks between the readings rime gives a word
    assert jyutping.get_jyutping('公園價錢', ' ') == 'gung1 jyun2 gaa3 cin4'
    assert jyutping.get_jyutping('澳門郵局', ' ') == 'ou3 mun2 jau4 guk2'
    # the modal 會 after 都, while 'metropolis' keeps wui6
    assert jyutping.get_jyutping('我哋都會去', ' ') == 'ngo5 dei6 dou1 wui5 heoi3'
    assert jyutping.get_jyutping('國際大都會', ' ') == 'gwok3 zai3 daai6 dou1 wui6'
    # 揾 is 搵, 呢 before 就 is the particle, and the particle defaults
    assert jyutping.get_jyutping('去揾佢', ' ') == 'heoi3 wan2 keoi5'
    assert jyutping.get_jyutping('佢呢就走', ' ') == 'keoi5 ne1 zau6 zau2'
    assert jyutping.get_jyutping('但係呢', ' ') == 'daan6 hai6 ne1'
    assert jyutping.get_jyutping('好正囖', ' ') == 'hou2 zeng3 lo1'
    assert jyutping.get_jyutping('係㗎得嘞', ' ') == 'hai6 gaa3 dak1 laak3'


def test_corpus_tuned_readings(jyutping):
    # 1.3.0: 呢 alone is the particle, and the demonstrative before a
    # classifier or a number, unless a word such as 一定 follows
    assert jyutping.get_jyutping('呢間酒店', ' ') == 'ni1 gaan1 zau2 dim3'
    assert jyutping.get_jyutping('佢呢一定唔肯', ' ') == 'keoi5 ne1 jat1 ding6 m4 hang2'
    assert jyutping.get_jyutping('啲錢呢邊個畀你', ' ').split()[2] == 'ne1'
    # 重 alone is 'still', 'heavy' comes from words; 咁 'like this' is gam2
    assert jyutping.get_jyutping('佢重有一個', ' ').split()[1] == 'zung6'
    assert jyutping.get_jyutping('好重', ' ') == 'hou2 cung5'
    assert jyutping.get_jyutping('就係咁', ' ') == 'zau6 hai6 gam2'
    assert jyutping.get_jyutping('咁樣做', ' ') == 'gam2 joeng2 zou6'
    assert jyutping.get_jyutping('咁大', ' ') == 'gam3 daai6'
    # particles: the usual tone at the end of a word, standard spellings
    assert jyutping.get_jyutping('你做乜啊', ' ') == 'nei5 zou6 mat1 aa3'
    assert jyutping.get_jyutping('下星期啦', ' ') == 'haa6 sing1 kei4 laa1'
    assert jyutping.get_jyutping('嗯') == 'm6'
    assert not [w for w, r in jyutping._words.items()
                if re.search(r'\b(la[134]|a[13]|ga[34]|ma3|za3)\b', r)]
    # 1.3.1: 平 'cheap' after a degree word, while names ending in 平 and
    # 平靜 keep ping4; 當 'treat as' before X係, 'when' otherwise
    assert jyutping.get_jyutping('超平。', ' ') == 'ciu1 peng4 。'
    assert jyutping.get_jyutping('蔣平。', ' ') == 'zoeng2 ping4 。'
    assert jyutping.get_jyutping('好平靜', ' ') == 'hou2 ping4 zing6'
    assert jyutping.get_jyutping('佢哋打平', ' ').split()[-1] == 'ping4'
    assert jyutping.get_jyutping('我當佢係朋友', ' ').split()[1] == 'dong3'
    assert jyutping.get_jyutping('當佢哋到咗', ' ').split()[0] == 'dong1'
    assert jyutping.get_jyutping('當日', ' ') == 'dong1 jat6'
    assert jyutping.get_jyutping('喺呢個情況下', ' ').split()[-1] == 'haa6'
    # 1.3.2, after corrections sent from xjyutping-Tool: 袋 alone is the noun
    # doi2, the verb and the measure word doi6; 女 'daughter' is neoi2 at the
    # end of a run and before a particle, a verb or a number, 'female' neoi5
    # before a noun
    assert jyutping.get_jyutping('有冇自備購物袋?', ' ').split()[-2] == 'doi2'
    assert jyutping.get_jyutping('我今日冇帶袋，你幫我袋住先', ' ').split()[5::5] == ['doi2', 'doi6']
    assert jyutping.get_jyutping('買一袋米', ' ') == 'maai5 jat1 doi6 mai5'
    assert jyutping.get_jyutping('我個女三歲', ' ').split()[2] == 'neoi2'
    assert jyutping.get_jyutping('我有一個三歲嘅女', ' ').split()[-1] == 'neoi2'
    assert jyutping.get_jyutping('佢個女朋友係女同事', ' ').split()[2::4] == ['neoi5', 'neoi5']
    assert jyutping.get_jyutping('一男一女', ' ') == 'jat1 naam4 jat1 neoi5'
    assert jyutping.get_jyutping('涼茶舖', ' ') == 'loeng4 caa4 pou2'
    assert jyutping.get_jyutping('越南河', ' ') == 'jyut6 naam4 ho2'
    # 吃飯 is hek3 faan6, while rime's 喫飯 keeps the colloquial jaak3
    assert jyutping.get_jyutping('我哋去吃飯', ' ') == 'ngo5 dei6 heoi3 hek3 faan6'
    assert jyutping.get_jyutping('喫飯', ' ') == 'jaak3 faan6'


def test_frequency_tie_break(jyutping):
    # among splits with as many words and single characters, the most usual
    # words win, not the longer final word
    assert [s.text for s in jyutping.segment('步行街')] == ['步行', '街']
    assert jyutping.get_jyutping('之後改名叫北京', ' ') == 'zi1 hau6 goi2 meng2 giu3 bak1 ging1'
    assert jyutping.get_jyutping('影相等活動', ' ') == 'jing2 soeng2 dang2 wut6 dung6'
    assert jyutping.get_jyutping('有人為咗照顧佢', ' ').split()[2] == 'wai6'
    # a word set by the user wins such a tie
    j = Jyutping()
    j.set_jyutping('行街', 'haang4 gaai1')
    assert [s.text for s in j.segment('步行街')] == ['步', '行街']


def test_variants(jyutping):
    assert jyutping.get_jyutping('因為') == jyutping.get_jyutping('因爲') == 'jan1-wai6'
    assert jyutping.get_jyutping('裡面') == jyutping.get_jyutping('裏面') == 'leoi5-min6'
    assert jyutping.get_jyutping('説話') == jyutping.get_jyutping('說話') == 'syut3-waa6'


def test_runs(jyutping):
    assert jyutping.get_jyutping('銀\n行') == 'ngan4-hong4'      # a line break keeps the run
    assert jyutping.get_jyutping('銀\n\n行') == 'ngan4-haang4'   # a blank line ends it
    assert jyutping.get_jyutping('銀，行') == 'ngan4-，-haang4'


@pytest.mark.parametrize('end', ['\n', '\r', '\r\n', ' \n '])
def test_linebreak(jyutping, end):
    j = Jyutping(linebreak=True)
    text = '銀' + end + '行路'
    assert [r for _, r in j.annotate(text) if r] == ['ngan4', 'haang4', 'lou6']
    assert [r for _, r in jyutping.annotate(text) if r] == ['ngan4', 'hong4', 'lou6']
    assert j.get_jyutping('銀 行') == 'ngan4-hong4'


def test_runs_cr_line_ends(jyutping):
    # TeX ends a line at LF, CR or CRLF (frozen from the TeX package's log)
    assert jyutping.get_jyutping('佢好辛苦呢\r\r銀\r\r行') == 'keoi5-hou2-san1-fu2-ne1-ngan4-haang4'
    assert [s.text for s in jyutping.segment('行\r\n乙\n\r丙')] == ['行', '乙', '丙']
    assert jyutping.get_jyutping('銀\r\n行') == 'ngan4-hong4'
    assert jyutping.get_jyutping('銀\r\n\r行') == 'ngan4-haang4'


# --- set_jyutping ----------------------------------------------------------

def test_set_jyutping_char():
    j = Jyutping()
    j.set_jyutping('重', 'zung6')
    assert j.segment('佢重未嚟')[1] == Segment('重', ['zung6'], 'u')
    assert j.get_jyutping('重新') == 'cung4-san1'   # words still win


def test_set_jyutping_word():
    j = Jyutping()
    j.set_jyutping('重話', 'zung6 waa6')
    assert j.segment('句重話')[-1] == Segment('重話', ['zung6', 'waa6'], 'u')
    j.set_jyutping('銀行', ' ngan4  hong2 ')      # beats the word list
    assert j.segment('銀行') == [Segment('銀行', ['ngan4', 'hong2'], 'u')]
    j.set_jyutping('一二三四五六七八九', 'jat1 ji6 saam1 sei3 ng5 luk6 cat1 baat3 gau2')
    assert len(j.segment('一二三四五六七八九')) == 1


def test_set_jyutping_variant_spelling():
    j = Jyutping()
    j.set_jyutping('為食', 'wai6 sik6')
    assert j.segment('爲食') == [Segment('爲食', ['wai6', 'sik6'], 'u')]


def test_set_jyutping_char_not_in_data():
    # like \setjyutping: read without context, and it ends the run (TeX log)
    j = Jyutping()
    j.set_jyutping('\U0002a736', 'keoi5')
    assert j.segment('\U0002a736哋去咗') == [
        Segment('\U0002a736', ['keoi5'], 'u'), Segment('哋', ['dei6'], 's'),
        Segment('去', ['heoi3'], 's'), Segment('咗', ['zo2'], 's')]
    assert j.annotate('\U0002a736哋')[0] == ('\U0002a736', 'keoi5')
    assert j.get_jyutpings('\U0002a736哋')[0] == 'keoi5-dei6'


def test_set_jyutping_ignores_spaces():
    j = Jyutping()
    j.set_jyutping('重 話', 'zung6 waa6')
    assert j.segment('佢重話唔去')[1] == Segment('重話', ['zung6', 'waa6'], 'u')


def test_set_jyutping_count_mismatch():
    j = Jyutping()
    with pytest.raises(ValueError):
        j.set_jyutping('銀行', 'ngan4')
    with pytest.raises(ValueError):
        j.set_jyutping('', '')
    with pytest.raises(ValueError):
        j.set_jyutping(' ', 'si1')


# --- lazy sounds -------------------------------------------------------------

def test_lazy_default_off(jyutping):
    assert jyutping.lazy is False
    assert jyutping.get_jyutping('你我國五') == 'nei5-ngo5-gwok3-ng5'


def test_lazy_rules():
    j = Jyutping(lazy=True)
    assert j.get_jyutping('你') == 'lei5'                         # n- -> l-
    assert j.get_jyutping('我牛') == 'o5-au4'                     # ng- dropped
    assert j.get_jyutping('國廣狂瓜') == 'gok3-gong2-kong4-gwaa1'  # gw, kw before o
    assert j.get_jyutping('五唔') == 'm5-m4'                      # ng alone -> m
    assert j.get_jyutping('講角') == 'gong2-gok3'                 # finals kept


def test_lazy_all():
    j = Jyutping(lazy='all')
    assert j.get_jyutping('講角國五香港') == 'gon2-got3-got3-m5-hoen1-gon2'


def test_lazy_override():
    j = Jyutping(lazy=True)
    assert j.get_jyutping('國', lazy=False) == 'gwok3'
    assert j.get_jyutping('國', lazy='all') == 'got3'
    assert j.get_jyutpings('國', lazy='all')[0] == 'got3'
    assert j.annotate('我', tone_marks='fancy', lazy=True) == [('我', 'oˏ₅')]
    assert Jyutping().segment('我', lazy=True) == [Segment('我', ['o5'], 's')]
    for bad in ('yes', 2):
        with pytest.raises(ValueError):
            j.get_jyutping('國', lazy=bad)
    with pytest.raises(ValueError):
        Jyutping(lazy='some')


def test_lazy_leaves_user_readings():
    j = Jyutping(lazy='all')
    j.set_jyutping('你', 'nei5')
    j.set_jyutping('廣角', 'gwong2 gok3')
    assert j.get_jyutping('你我廣角') == 'nei5-o5-gwong2-gok3'


# --- simplified characters -------------------------------------------------

# text, script, what detect_script says, segments as text/readings/type: the
# test vectors of plans/simplified-data-format.md, section 9
SIMPLIFIED_VECTORS = """
银行里面有三只猫 simplified simplified 银行/ngan4.hong4/w 里面/leoi5.min6/w 有/jau5/s 三/saam1/s 只/zek3/s 猫/maau1/s
我只有一只猫 simplified simplified 我/ngo5/s 只有/zi2.jau5/w 一/jat1/s 只/zek3/s 猫/maau1/s
呢只狗好大只 simplified none 呢/ni1/m 只/zek3/s 狗/gau2/s 好/hou2/m 大只/daai6.zek3/w
佢只脚好痛 simplified none 佢/keoi5/s 只/zek3/s 脚/goek3/s 好/hou2/m 痛/tung3/s
最多只可以落一百万 simplified none 最多/zeoi3.do1/w 只/zi2/s 可以/ho2.ji5/w 落/lok6/s 一/jat1/s 百万/baak3.maan6/w
走咗二十几里路 simplified none 走/zau2/s 咗/zo2/s 二/ji6/s 十/sap6/s 几/gei2/s 里路/lei5.lou6/w
公里 simplified none 公里/gung1.lei5/w
皇后大道 simplified none 皇后/wong4.hau6/w 大道/daai6.dou6/w
洗干净件衫，吹干头发 simplified simplified 洗/sai2/s 干净/gon1.zeng6/w 件衫/gin6.saam1/w 吹/ceoi1/s 干/gon1/s 头发/tau4.faat3/w
放松啲，唔好郁 simplified none 放松/fong3.sung1/w 啲/di1/s 唔好/m4.hou2/w 郁/juk1/s
回复佢个电话 simplified simplified 回复/wui4.fuk1/w 佢/keoi5/s 个/go3/s 电话/din6.waa2/w
张台上面有只表 simplified simplified 张/zoeng1/s 台/toi2/s 上面/soeng6.min6/w 有只/jau5.zek3/w 表/biu2/s
吓到我，睇吓先 simplified none 吓/haak3/m 到/dou3/m 我/ngo5/s 睇/tai2/s 吓/haa5/m 先/sin1/s
成只熊猫咁 simplified simplified 成/seng4/s 只/zek3/s 熊猫/hung4.maau1/w 咁/gam2/s
佢话唔系咁 simplified none 佢/keoi5/s 话/waa6/s 唔系/m4.hai6/w 咁/gam2/s
间铺执咗 simplified simplified 间/gaan1/m 铺/pou3/s 执/zap1/s 咗/zo2/s
我都系咁噶，你知噶啦 simplified none 我/ngo5/s 都系/dou1.hai6/w 咁/gam2/s 噶/gaa3/m 你知/nei5.zi1/w 噶啦/gaa3.laa1/w
准噶尔盆地 simplified simplified 准/zeon2/s 噶尔/got3.ji5/w 盆地/pun4.dei6/w
準噶爾盆地 traditional traditional 準/zeon2/s 噶/got3/s 爾/ji5/s 盆地/pun4.dei6/w
係咁噶 traditional traditional 係咁/hai6.gam2/w 噶/got3/s
着紧 simplified simplified 着紧/zoek6.gan2/w
吃饭未 simplified simplified 吃饭/hek3.faan6/w 未/mei6/s
吃飯未 traditional traditional 吃飯/hek3.faan6/w 未/mei6/s
吃屎 simplified none 吃屎/hek3.si2/w
吃屎 traditional none 吃屎/hek3.si2/w
我们来了 traditional simplified 我们/ngo5.mun4/w 来/loi4/s 了/liu5/s
馬来西亞 traditional traditional 馬来西亞/maa5.loi4.sai1.aa3/w
里干只 traditional none 里/lei5/s 干/gon1/s 只/zi2/s
里干只 simplified none 里/leoi5/s 干/gon1/s 只/zi2/s
苧 traditional none 苧/cyu5/s
苧 simplified none 苧/ning4/s
苎麻 simplified simplified 苎/cyu5/s 麻/maa4/s
我只有三只 auto none 我/ngo5/s 只有/zi2.jau5/w 三/saam1/s 只/zek3/s
这里有三只猫 auto simplified 这里/ze2.leoi5/w 有/jau5/s 三/saam1/s 只/zek3/s 猫/maau1/s
這裏有三隻貓 auto traditional 這裏/ze2.leoi5/w 有/jau5/s 三/saam1/s 隻/zek3/s 貓/maau1/s
呢度有三只猫，嗰度有兩隻狗 auto traditional 呢度/nei1.dou6/w 有/jau5/s 三/saam1/s 只/zek3/s 猫/maau1/s 嗰度/go2.dou6/w 有/jau5/s 兩/loeng5/s 隻/zek3/s 狗/gau2/s
"""


@pytest.mark.parametrize('line', SIMPLIFIED_VECTORS.strip().split('\n'))
def test_simplified_vectors(line):
    text, script, detected, *segments = line.split()
    j = Jyutping(script=script)
    assert ['%s/%s/%s' % (s.text, '.'.join(s.readings), s.type) for s in j.segment(text)] == segments
    assert (j.detect_script(text) or 'none') == detected


def test_script_option(jyutping):
    assert jyutping.script == 'auto'
    assert jyutping.get_jyutping('里干只', script='simplified') == 'leoi5-gon1-zi2'
    assert jyutping.get_jyutping('里干只', script='traditional') == 'lei5-gon1-zi2'
    assert jyutping.get_jyutpings('三只', script='simplified', n=1) == ['saam1-zek3']
    assert jyutping.annotate('三只', script='simplified')[1] == ('只', 'zek3')
    assert jyutping.segment('三只', script='simplified')[1] == Segment('只', ['zek3'], 's')
    assert Jyutping(script='simplified').get_jyutping('里', script='traditional') == 'lei5'
    for bad in ('trad', 'Simplified', ''):
        with pytest.raises(ValueError):
            jyutping.get_jyutping('里', script=bad)
    with pytest.raises(ValueError):
        Jyutping(script='hk')


def test_simplified_only_characters_in_traditional_text(jyutping):
    """们 is read in every mode, and the output keeps the typed characters."""
    for script in ('auto', 'traditional', 'simplified'):
        assert jyutping.get_jyutping('我们', script=script) == 'ngo5-mun4'
    assert jyutping.annotate('这里') == [('这', 'ze2'), ('里', 'leoi5')]


def test_detect_script(jyutping):
    assert jyutping.detect_script('这个') == 'simplified'
    assert jyutping.detect_script('這個') == 'traditional'
    assert all(jyutping.detect_script(c) == 'simplified' for c in '黄抛匀')   # no listed word is spelt with them
    assert jyutping.detect_script('我只有三只') is None          # shared characters only
    assert jyutping.detect_script('Hello') is None
    assert jyutping.detect_script('馬来西亞華人') == 'traditional'  # a stray 来 is outvoted


def test_auto_by_paragraph(jyutping):
    """Each paragraph is detected on its own; one without evidence follows
    the whole text, and a text without evidence is traditional."""
    assert [r for _, r in jyutping.annotate('這裏有三隻\n\n这里有三只')] == \
        ['ze2', 'leoi5', 'jau5', 'saam1', 'zek3', None, None, 'ze2', 'leoi5', 'jau5', 'saam1', 'zek3']
    assert [r for _, r in jyutping.annotate('这个\n\n有叶')][-1] == 'jip6'
    assert [r for _, r in jyutping.annotate('這個\n\n有叶')][-1] == 'hip3'
    assert jyutping.get_jyutping('有叶') == 'jau5-hip3'


def test_set_jyutping_both_scripts():
    """A user's word is found as typed and in the other script."""
    for script in ('simplified', 'traditional'):
        j = Jyutping(script=script)
        j.set_jyutping('回复', 'wui4 fuk6')
        assert j.segment('回复') == [Segment('回复', ['wui4', 'fuk6'], 'u')]
    j = Jyutping()
    j.set_jyutping('當我', 'dong3 ngo5')
    assert j.segment('当我', script='simplified') == [Segment('当我', ['dong3', 'ngo5'], 'u')]
    j.set_jyutping('这个', 'ze5 go3')
    assert j.segment('這個', script='simplified') == [Segment('這個', ['ze5', 'go3'], 'u')]
    assert j.segment('這个', script='traditional') == [Segment('這个', ['ze5', 'go3'], 'u')]
    j.set_jyutping('只', 'zek3')                # a character: as typed only
    assert j.get_jyutping('只隻', script='simplified') == 'zek3-zek3'


def test_lazy_and_simplified():
    j = Jyutping(lazy=True, script='simplified')
    assert j.get_jyutping('我们去广州') == 'o5-mun4-heoi3-gong2-zau1'
    assert j.segment('你') == [Segment('你', ['lei5'], 's')]
    assert Jyutping().get_jyutping('国语', lazy='all', script='simplified') == 'got3-jyu5'


# --- annotate ----------------------------------------------------------------

def test_annotate(jyutping):
    assert jyutping.annotate('我哋 go 銀行！') == [
        ('我', 'ngo5'), ('哋', 'dei6'), (' ', None), ('g', None), ('o', None),
        (' ', None), ('銀', 'ngan4'), ('行', 'hong4'), ('！', None)]
    assert jyutping.annotate('行', tone_marks='fancy') == [('行', 'haang\u02ce\u2084')]


# --- initials ------------------------------------------------------------

def test_get_initial(jyutping):
    assert jyutping.get_initial('你') == 'N'
    assert jyutping.get_initial('A') == 'A'


def test_get_initials(jyutping):
    assert jyutping.get_initials('你好') == 'N-H'
    assert jyutping.get_initials('銀行') == 'N-H'


def test_get_initials_with_splitter(jyutping):
    assert jyutping.get_initials('你好', ' ') == 'N H'
    assert jyutping.get_initials('你好', '') == 'NH'


def test_get_initials_full(jyutping):
    assert jyutping.get_initials('我去廣州', full=True) == 'NG-H-GW-Z'
    assert jyutping.get_initials('群', full=True) == 'KW'
    # no initial consonant: 唔 m4, 五 ng5 (syllabic nasals), 屋 uk1
    assert jyutping.get_initials('唔五屋', full=True) == '--'
    assert jyutping.get_initials('唔五屋') == 'M-N-U'


# --- combinations ------------------------------------------------------------

def test_get_jyutpings_with_default_splitter(jyutping):
    assert jyutping.get_jyutpings('香港') == ['hoeng1-gong2']


def test_get_jyutpings_single_char(jyutping):
    assert jyutping.get_jyutpings('行', splitter='') == ['haang4', 'hang4', 'hong4', 'hong2', 'hang6']


def test_get_jyutpings_context_first(jyutping):
    combs = jyutping.get_jyutpings('銀行', n=100)
    assert combs[0] == 'ngan4-hong4'
    assert len(combs) == len(set(combs)) == 5


def test_get_jyutpings_two_chars(jyutping):
    combs1 = jyutping.get_jyutpings('音', splitter='', n=100)
    combs2 = jyutping.get_jyutpings('樂', splitter='', n=100)
    combs12 = jyutping.get_jyutpings('音樂', splitter='', n=100)
    assert len(combs12) == len(combs1) * len(combs2)
    assert combs12[0] == 'jam1ngok6'


def test_get_jyutpings_no_tones_uniq(jyutping):
    assert jyutping.get_jyutpings('行', tone_marks=None) == ['haang', 'hang', 'hong']


def test_get_jyutpings_max_num(jyutping):
    assert len(jyutping.get_jyutpings('音樂', splitter='', n=2)) == 2


def test_get_jyutpings_mixed_words(jyutping):
    assert jyutping.get_jyutpings('ABC長123', splitter=' ') == ['ABC coeng4 123', 'ABC zoeng2 123']


def test_get_jyutpings_long_seq(jyutping):
    text = (HERE / 'parity_corpus.txt').read_text(encoding='utf8')
    assert len(jyutping.get_jyutpings(text, n=20)) == 20
    assert len(jyutping.get_jyutpings(text)) == 10   # limited to 10 by default


def test_empty(jyutping):
    assert jyutping.get_jyutping('') == ''
    assert jyutping.get_jyutpings('') == ['']
    assert jyutping.annotate('') == []
    assert jyutping.segment('') == []
    assert jyutping.get_initials('') == ''


# --- parity with the TeX package -------------------------------------------

def test_parity_with_tex_package():
    """Every segment, reading and type equals the TeX package's debug log.

    parity_corpus.txt is plain text with \\setjyutping lines; it starts with
    the text of xjyutping-tex/tests/regression.tex, its commands resolved into
    the runs TeX makes of them.  parity_expected.txt is the debug log of
    parity.tex (see there), last regenerated 2026-12-26 from the working copy after xjyutping-tex 2.0.2.
    """
    j = Jyutping()
    corpus = (HERE / 'parity_corpus.txt').read_text(encoding='utf8')
    parts = re.split(r'\\setjyutping\{(.*?)\}\{(.*?)\}', corpus)
    got = []
    for k in range(0, len(parts), 3):
        for s in j.segment(parts[k]):
            log = ''.join('%s%s:%s' % (c, r, s.type) for c, r in zip(s.text, s.readings))
            if s.type == 'm':
                default, others, _ = j._chars[s.text]
                log += '(%s)' % ' '.join(r for r in [default] + others if r != s.readings[0])
            got.append(log)
        if k + 2 < len(parts):
            j.set_jyutping(parts[k + 1], parts[k + 2])
    lines = (HERE / 'parity_expected.txt').read_text(encoding='utf8').splitlines()
    expected = [seg for line in lines for seg in line[len('xjyutping> '):-len(' |')].split(' |')]
    assert len(expected) > 400
    assert got == expected


# --- fixes of 2026-12 --------------------------------------------------------

def test_lazy_all_spares_i_u_e():
    j = Jyutping(lazy='all')
    assert j.get_jyutping('講國香') == 'gon2-got3-hoen1'
    assert j.get_jyutping('星色東六') == 'sing1-sik1-dung1-luk6'


def test_user_word_with_character_outside_the_data():
    j = Jyutping()
    j.set_jyutping('𰻝𰻝麵', 'biang4 biang4 min6')
    assert j.get_jyutping('食𰻝𰻝麵') == 'sik6-biang4-biang4-min6'
    assert j.segment('𰻝𰻝麵')[0].type == 'u'


def test_single_reading_is_trimmed():
    j = Jyutping()
    j.set_jyutping('行', '  haang4 ')
    assert j.get_jyutping('行') == 'haang4'


def test_particle_ne1_before_zi2_bat1_gwo3(jyutping):
    assert jyutping.get_jyutping('呢只不過係').startswith('ne1-zi2')


def test_compatibility_characters(jyutping):
    assert jyutping.get_jyutping('⼈') == jyutping.get_jyutping('人')    # Kangxi radical
    assert jyutping.get_jyutping('車') == jyutping.get_jyutping('車')
    assert jyutping.detect_script('⼈') is None
    assert jyutping.detect_script('車') == 'traditional'
    assert jyutping.get_jyutping('車里', ' ') == jyutping.get_jyutping('車里', ' ')


def test_compatibility_characters_in_words(jyutping):
    for typed, plain in (('銀\u2f8f', '銀行'), ('\ufa16肉', '猪肉'), ('公\u2fa5', '公里'),
                         ('这\u2fa5有三只', '这里有三只')):
        assert jyutping.get_jyutping(typed) == jyutping.get_jyutping(plain)
        assert ''.join(s.text for s in jyutping.segment(typed)) == typed
        assert jyutping.detect_script(typed) == jyutping.detect_script(plain)
    j = Jyutping()
    j.set_jyutping('\u2f08', 'jan4')
    assert j.get_jyutping('人') == j.get_jyutping('\u2f08') == 'jan4'


@pytest.mark.parametrize('c', ['\u200b', '\ufe00', '\U000e0100'])
def test_invisible_characters_keep_a_word(jyutping, c):
    assert jyutping.get_jyutping('銀' + c + '行' + c) == 'ngan4-hong4'
    assert jyutping.get_jyutping('銀 ' + c + '行') == 'ngan4-hong4'
    assert jyutping.get_jyutping('行' + c + ' ') == 'haang4-' + c + ' '     # as a space alone
    assert jyutping.get_jyutping(c) == c
    assert jyutping.get_jyutping('❤\ufe0f行') == '❤\ufe0f-haang4'


@pytest.mark.parametrize('c', ['\ufe00', '\ufe0f', '\U000e0100', '\U000e01ef'])
def test_variation_selectors_keep_a_word(jyutping, c):
    assert [r for _, r in jyutping.annotate('銀%s行%s' % (c, c))] == ['ngan4', None, 'hong4', None]


@pytest.mark.parametrize('end', ['\n', '\r', '\r\n'])
def test_paragraphs_of_every_line_end(jyutping, end):
    def last(breaks):
        return jyutping.annotate('这个' + breaks + '這個這個，有叶')[-1][1]
    assert last(end) == last(end + ' ' + end) == 'hip3'
    text = '這個這個' + '%s' + '这个，有叶'
    assert jyutping.annotate(text % end)[-1][1] == 'hip3'           # one paragraph
    assert jyutping.annotate(text % (end + end))[-1][1] == 'jip6'   # two


def test_initials_take_lazy_and_script(jyutping):
    assert jyutping.get_initials('你我', lazy=True) == 'L-O'
    assert jyutping.get_initial('我', full=True, lazy=True) == ''
    assert jyutping.get_initials('叶', script='simplified') == 'J'     # 葉 jip6
    assert jyutping.get_initials('叶', script='traditional') == 'H'    # hip6
    j = Jyutping(lazy=True)
    assert j.get_initial('你') == 'L' and j.get_initial('你', lazy=False) == 'N'
    with pytest.raises(ValueError):
        jyutping.get_initials('你', script='both')


def test_alternatives_of_simplified_text():
    # 后 typed in simplified text is read as 後; its alternatives are those of 後
    alts = Jyutping().get_jyutpings('后', script='simplified', n=5)
    assert alts[0] == 'hau6' and 'hau6' in alts


def test_words_do_not_undo_the_rules(jyutping):
    # rime reads 咁 gam3 and 呢 as the particle in these
    assert jyutping.get_jyutping('呢趟車', ' ') == 'ni1 tong3 ce1'
    assert jyutping.get_jyutping('咁呢，咁又點', ' ') == 'gam2 ne1 ， gam2 jau6 dim2'


def test_shops_in_hong(jyutping):
    for text, last in (('金行', 'hong2'), ('鐘錶行', 'hong2'), ('钟表行', 'hong2'), ('糧行', 'hong2'),
                       ('五金行業', 'hong4 jip6'), ('地產行情', 'hong4 cing4'), ('不當行為', 'hang4 wai4'),
                       ('程咬金行入嚟', 'haang4 jap6 lai4'), ('見到呂布行入嚟', 'haang4 jap6 lai4')):
        assert jyutping.get_jyutping(text, ' ').endswith(last), text


def test_general_and_town_head(jyutping):
    for text, want in (('海軍上將', 'zoeng3'), ('五虎上將', 'zoeng3'), ('海军中将', 'zoeng3'),
                       ('歷史上將', 'zoeng1'), ('馬上將', 'zoeng1'), ('過程中將', 'zoeng1'),
                       ('鎮長', 'zoeng2'), ('镇长', 'zoeng2'), ('坐鎮長江', 'coeng4 gong1')):
        assert jyutping.get_jyutping(text, ' ').endswith(want), text


def test_measure_word_deng2(jyutping):
    for text, want in (('呢頂帽', 'ni1 deng2 mou2'), ('呢頂轎', 'ni1 deng2 kiu2'),
                       ('呢顶轿', 'ni1 deng2 kiu2'), ('佢呢頂唔順', 'keoi5 ne1 ding2 m4 seon6')):
        assert jyutping.get_jyutping(text, ' ') == want


def test_trees_and_where(jyutping):
    for text, last in (('池邊樹', 'syu6'), ('路邊樹', 'syu6'), ('路边树', 'syu6'), ('佢喺邊樹', 'syu3')):
        assert jyutping.get_jyutping(text, ' ').endswith(last), text


def test_and_some_leng4(jyutping):
    for text in ('三十零歲', '十零個人', '廿零歲', '個零月', '成個零月', '百零萬', '三十零岁'):
        assert ' leng4 ' in jyutping.get_jyutping(text, ' '), text
    for text in ('零歲到兩歲', '三百零五'):
        assert 'ling4' in jyutping.get_jyutping(text, ' '), text
    assert jyutping.get_jyutping('三十零只', ' ', script='simplified').endswith('leng4 zek3')


def test_words_of_other_sources(jyutping):
    for text, want in (('房門口', 'fong2 mun4 hau2'), ('冚被', 'kam2 pei5'), ('灰心喪志', 'fui1 sam1 song3 zi3'),
                       ('什錦', 'zaap6 gam2'), ('什锦炒面', 'zaap6 gam2 caau2 min6'), ('撥扇', 'put3 sin3'),
                       ('橄欖核', 'gaam3 laam2 wat6'), ('揸咪', 'zaa1 mai1'), ('兩疋布', 'loeng5 pat1 bou3'),
                       ('喺度計數', 'hai2 dou6 gai3 sou3')):
        assert jyutping.get_jyutping(text, ' ') == want


def test_corrections_2026_12_07(jyutping):
    # AA地 'somewhat A': the second A takes tone 2 (unless 1 or 2), 地 is dei2
    for text, want in [('熱熱地', 'jit6 jit2 dei2'), ('涼涼地', 'loeng4 loeng2 dei2'),
                       ('凍凍哋', 'dung3 dung2 dei2'), ('痕痕地', 'han4 han2 dei2'),
                       ('香香地', 'hoeng1 hoeng1 dei2'), ('貴貴地', 'gwai3 gwai2 dei2'),
                       ('重重地', 'cung5 cung2 dei2'), ('韌韌地', 'ngan6 ngan2 dei2'),
                       ('平平地', 'peng4 peng2 dei2'), ('輕輕地', 'heng1 heng1 dei2')]:
        assert jyutping.get_jyutping(text, splitter=' ') == want
    assert jyutping.get_jyutping('著西裝打呔', splitter=' ').startswith('zoek3')
    assert jyutping.get_jyutping('上晒堂', splitter=' ').startswith('soeng5')
    assert jyutping.get_jyutping('樂而忘返', splitter=' ').endswith('faan2')


def test_command_line():
    def run(*args, stdin=''):
        env = dict(os.environ, PYTHONPATH=str(DATA_DIR.parents[1]))
        out = subprocess.run([sys.executable, '-m', 'xjyutping', *args], env=env,
                             input=stdin.encode(), stdout=subprocess.PIPE, check=True)
        return out.stdout.decode().splitlines()

    assert run('銀行', '行路') == ['ngan4 hong4 haang4 lou6']
    assert run('--tone-marks', 'none', '--splitter', '-', '--lazy', '我') == ['o']
    # a line per line; 里 is read in the script of its paragraph
    assert run(stdin='\ufeff这里\r\n里\n') == ['ze2 leoi5', 'leoi5']


@pytest.mark.parametrize('text, reading', [
    ('買到', 'dou2'), ('嚟到', 'dou3'),            # the character before
    ('食到而家', 'dou3'),                          # the characters after come first
    ('咁跳舞', 'gam2'), ('咁靚', 'gam3'), ('慢慢咁', 'gam2'),
    ('使錢', 'sai2'), ('唔好使佢', 'si2'),           # ^, the start of the run
    ('隻貓', 'zek3'), ('三只', 'zek3'), ('我只想', 'zi2'),
])
def test_context_rules(jyutping, text, reading):
    """The reading of a character standing alone by the ones around it."""
    c = next(c for c in '到咁使隻只' if c in text)
    assert dict(jyutping.annotate(text))[c] == reading
