# -*- coding: utf-8 -*-
"""Henüz docking yapılmamış hedefler için sayfa üretici."""
import json, os, re

BASE = open('/home/user/art2/base_template.html', encoding='utf-8').read()

# results bölümünü ve buton metnini değiştir
NEW_RESULTS = '''    <div id="results" hidden>
      <div class="warn">
        <b>Önce şunu bilin:</b> Bu proteine <u>henüz docking yapılmadı</u>. Aşağıdaki sayılar,
        sorgum bileşiklerinin hangi insan proteinlerini hedefleyebileceğini tahmin eden
        SwissTargetPrediction analizinden geliyor. Uydurulmuş bağlanma skoru yok.
      </div>
      <div class="rgrid">
        <div class="card">
          <h3>Sorgum bileşikleri bu proteini ne sıklıkta işaret etti?</h3>
          <p class="sub">Taranan __NMOL__ molekülün kaçı bu proteini olası hedef olarak verdi.</p>
          <div id="bars"></div>
          <p class="legend"><span><b style="background:var(--sprout)"></b>Bu protein</span>
            <span><b style="background:light-dark(#8a8f80,#6e7a66)"></b>Diğer hedefler</span></p>
          <p class="note">__BARNOTE__</p>
        </div>
        <div class="card">
          <h3>Bu ne demek? Dört başlıkta</h3>
          <p class="sub">Akademik terim yok.</p>
          <ul class="simple">__SIMPLE__</ul>
        </div>
      </div>

      <div class="rgrid">
        <div class="card">
          <h3>Ekrandaki 3B yapıda ne görüyorsunuz?</h3>
          <p class="sub">Sorgum molekülü değil, bu proteinin kendi deneysel yapısı.</p>
          <ul class="simple">__SEE__</ul>
        </div>
        <div class="card">
          <h3>Sıradaki adım</h3>
          <p class="sub">Bu sayfanın skorlu hâline giden yol.</p>
          <ul class="simple">__NEXT__</ul>
          <p class="note">__CAVEAT__</p>
        </div>
      </div>
    </div>'''

EXTRA_CSS = '''.warn{background:light-dark(#fdf1e6,#2a2015);border:1px solid light-dark(#e9c9a6,#5a3f20);
  border-left:5px solid var(--brick);border-radius:12px;padding:14px 18px;margin-top:22px;font-size:15px}
.warn b{font-family:Outfit,sans-serif}
'''


def simple(items):
    return ''.join('<li><span class="n">%d</span><span><strong>%s</strong><span>%s</span></span></li>'
                   % (i + 1, a, b) for i, (a, b) in enumerate(items))


def facts(items):
    return ''.join('<div class="fact"><dt>%s</dt><dd>%s<span>%s</span></dd></div>' % i for i in items)


PAGES = {}

PAGES['akr1b1'] = dict(
    title='AKR1B1 · Sorgum hedef tahmini',
    badge='Şeker yolu enzimi · tümör ilerlemesi',
    pdb='1US0',
    h1='AKR1B1',
    sub='Aldoz redüktaz · hedef tahmininde 6. sırada çıkan insan enzimi',
    lede='AKR1B1 (aldoz redüktaz), hücredeki fazla şekeri sorbitole çeviren enzim. Diyabet '
         'komplikasyonlarının klasik ilaç hedefi; son yıllarda kolon, meme ve akciğer tümörlerinde de '
         'fazla üretildiği, iltihabı ve tümör büyümesini desteklediği gösterildi. Sorgum '
         'bileşiklerinin hedef tahmininde karbonik anhidrazlardan sonra en sık çıkan enzimlerden biri.',
    facts=facts([
        ('Hedef tahmininde sıklık', '%25,4', 'Taranan 63 molekülün 16’sı bu enzimi işaret etti'),
        ('Ekrandaki yapı', '1US0', 'İnsan aldoz redüktaz, 0,66 Å çözünürlük — dünyanın en keskin protein yapılarından'),
        ('Docking durumu', 'Yapılmadı', 'Glide SP taraması CA II, CA XII ve COX-2 için yapıldı'),
    ]),
    prot='1us0_prot.pdb',
    cofactors=['NDP'],
    ligs=[('1us0_lig_ldt.pdb', 'Kokristal inhibitör (IDD594)')],
    nmol='63',
    bars=[
        dict(name='CA II (karbonik anhidraz II)', sub='docking yapıldı', v=-34.9, drug=True),
        dict(name='CA XII', sub='docking yapıldı', v=-30.2, drug=True),
        dict(name='CA IX', sub='docking yapılmadı', v=-28.6, drug=True),
        dict(name='AKR1B1', sub='bu sayfa', v=-25.4),
        dict(name='ESR2 (östrojen reseptörü β)', sub='docking yapılmadı', v=-20.6, drug=True),
    ],
    barnote='Değerler yüzde; çubuklar SwissTargetPrediction’da her hedefin çıkma sıklığını gösterir, '
            'bağlanma skoru değildir.',
    simple=simple([
        ('Hedef tahmini, docking değil.', 'SwissTargetPrediction bir molekülün şeklini, bilinen ilaç '
         'moleküllerinin şekilleriyle karşılaştırır ve "bu molekül şuna benziyor, muhtemelen aynı proteine '
         'bağlanır" der.'),
        ('16 sorgum bileşiği bu enzimi işaret etti.', 'Yani kütüphanenin dörtte biri AKR1B1’e bağlanabilecek '
         'yapıda. Bu, hedefi denemeye değer kılan bir sinyal.'),
        ('Ama ne kadar sıkı bağlandığını söylemez.', 'Onu ancak docking gösterir; bu enzim için o adım '
         'henüz atılmadı, bu yüzden sayfada skor yok.'),
    ]),
    see=simple([
        ('Kurdeleler proteinin kendisi.', 'Aldoz redüktazın namlu şeklinde katlanmış hâli; şeker molekülünü '
         'içine alıp dönüştürdüğü cep bu namlunun ağzında.'),
        ('Sarı çubuklar NADP+ kofaktörü.', 'Enzim onsuz çalışamaz; tepkimenin elektronunu taşıyan yardımcı molekül.'),
        ('Turuncu molekül referans inhibitör.', 'IDD594 adlı deneysel ilaç adayı. Sorgum bileşiği değil; '
         'cebin nerede olduğunu ve bir inhibitörün nasıl oturduğunu göstermek için duruyor.'),
    ]),
    nxt=simple([
        ('Grid kutusunu kur.', 'Ekrandaki inhibitörün bulunduğu yere göre, tıpkı CA II ve COX-2’de yapıldığı gibi.'),
        ('Glide SP ile kütüphaneyi tara.', 'Aynı 365 bileşik, aynı ayarlar; böylece skorlar diğer hedeflerle '
         'karşılaştırılabilir olur.'),
        ('Sonucu bu sayfaya ekle.', 'Skor tablosu ve ilaç kıyası, CA II sayfasındaki gibi buraya yerleşir.'),
    ]),
    caveat='Kıyas için bilinen AKR1B1 inhibitörleri: epalrestat (Japonya’da ruhsatlı) ve fidarestat. '
           'Docking yapılırsa bunlar referans olarak kullanılabilir.',
)

PAGES['esr2'] = dict(
    title='ESR2 · Sorgum hedef tahmini',
    badge='Meme ve prostat kanseri · hormon reseptörü',
    pdb='1QKM',
    h1='Östrojen reseptörü β',
    sub='ESR2 · flavonoidlerin doğal olarak bağlandığı reseptör',
    lede='ESR2 (östrojen reseptörü beta), hücre çekirdeğinde östrojeni yakalayıp hangi genlerin '
         'çalışacağına karar veren protein. Meme ve prostat kanserinde kritik: alfa tipi (ERα) hücre '
         'çoğalmasını hızlandırırken, beta tipi çoğu dokuda ona fren yapar. Bitkisel flavonoidlerin '
         'ERβ’ye bağlandığı bilinir — sorgum flavonoid açısından zengin olduğu için bu hedefin çıkması beklenen bir sonuç.',
    facts=facts([
        ('Hedef tahmininde sıklık', '%20,6', 'Taranan 63 molekülün 13’ü bu reseptörü işaret etti'),
        ('Ekrandaki yapı', '1QKM', 'İnsan ERβ, bağlı hâlde genistein — bir bitkisel izoflavon'),
        ('Docking durumu', 'Yapılmadı', 'Glide SP taraması CA II, CA XII ve COX-2 için yapıldı'),
    ]),
    prot='1qkm_prot.pdb',
    cofactors=[],
    ligs=[('1qkm_lig_gen.pdb', 'Genistein (bitkisel izoflavon)')],
    nmol='63',
    bars=[
        dict(name='CA II (karbonik anhidraz II)', sub='docking yapıldı', v=-34.9, drug=True),
        dict(name='CA XII', sub='docking yapıldı', v=-30.2, drug=True),
        dict(name='AKR1B1', sub='docking yapılmadı', v=-25.4, drug=True),
        dict(name='ESR2', sub='bu sayfa', v=-20.6),
        dict(name='ESR1 (alfa tipi)', sub='docking yapılmadı', v=-19.0, drug=True),
    ],
    barnote='Değerler yüzde; çubuklar SwissTargetPrediction’da her hedefin çıkma sıklığını gösterir, '
            'bağlanma skoru değildir.',
    simple=simple([
        ('Reseptör bir anahtar deliği.', 'Östrojen ya da ona benzeyen bir molekül içine oturduğunda reseptör '
         'şekil değiştirir ve hücredeki bazı genleri açar.'),
        ('Bitkisel flavonoidler bu deliğe uyuyor.', 'Ekrandaki genistein soyada bulunan bir izoflavon ve tam '
         'da bu cebe oturmuş hâlde. Sorgumun flavonoidleri ona yapıca çok benziyor.'),
        ('13 sorgum bileşiği bu reseptörü işaret etti.', 'Hedef tahmini sinyali güçlü; ne kadar sıkı '
         'bağlandıklarını görmek için docking gerekiyor, o adım henüz yapılmadı.'),
    ]),
    see=simple([
        ('Kurdeleler reseptörün ligand bağlama bölgesi.', 'Reseptörün tamamı değil, molekülü yakalayan ucu; '
         'sarmallardan oluşan kapalı bir sandık gibi.'),
        ('Turuncu molekül genistein.', 'Sandığın içine gömülü duruyor. Bir sorgum bileşiği bağlanırsa '
         'oturacağı yer tam olarak burası.'),
        ('Kapak sarmalı önemli.', 'Molekül girdikten sonra bir sarmal kapak gibi üstüne kapanır; '
         'reseptörün açılıp açılmayacağını bu kapanış belirler.'),
    ]),
    nxt=simple([
        ('Grid kutusunu genisteine göre kur.', 'Kokristal ligand zaten doğru yerde; kutu onun etrafına kurulur.'),
        ('Glide SP ile kütüphaneyi tara.', 'Sorgumun flavonoidleri genisteinle yarışabiliyor mu, orada görülür.'),
        ('ERα ile karşılaştır.', 'Seçicilik iddiası için alfa tipine de (PDB 1A52 gibi) aynı taramayı yapmak gerekir.'),
    ]),
    caveat='Dikkat: ERβ’ye bağlanmak tek başına "kanser tedavi eder" demek değil; bitkisel östrojenlerin '
           'etkisi dokuya göre değişir. Jüriye bunu söylemek, iddiayı zayıflatmaz, güçlendirir.',
)

PAGES['ca9'] = dict(
    title='CA IX · Sorgum hedef tahmini',
    badge='Tümör hipoksisi · en seçici kanser hedefi',
    pdb='3IAI',
    h1='Karbonik anhidraz IX',
    sub='CA IX · sağlıklı dokuda neredeyse yok, tümörde bol',
    lede='CA IX, karbonik anhidraz ailesinin kanserle en doğrudan bağlantılı üyesi. Tümörün '
         'oksijensiz kalan iç bölgelerinde üretimi fırlar ve hücrenin kendi içini nötr, dışını asidik '
         'tutmasını sağlar; bu asit, tümörün çevre dokuyu aşındırıp yayılmasına yardım eder. Sağlıklı '
         'dokularda neredeyse hiç bulunmaması onu çok çekici bir ilaç hedefi yapıyor.',
    facts=facts([
        ('Hedef tahmininde sıklık', '%28,6', 'Taranan 63 molekülün 18’i bu enzimi işaret etti — CA II ve CA XII’den sonra'),
        ('Ekrandaki yapı', '3IAI', 'İnsan CA IX katalitik bölgesi, bağlı hâlde asetazolamid'),
        ('Docking durumu', 'Yapılmadı', 'Aile üyeleri CA II ve CA XII için yapıldı'),
    ]),
    prot='3iai_prot.pdb',
    cofactors=['ZN'],
    ligs=[('3iai_lig_azm.pdb', 'Asetazolamid (ruhsatlı ilaç)')],
    nmol='63',
    bars=[
        dict(name='CA II', sub='docking yapıldı', v=-34.9, drug=True),
        dict(name='CA XII', sub='docking yapıldı', v=-30.2, drug=True),
        dict(name='CA IX', sub='bu sayfa', v=-28.6),
        dict(name='AKR1B1', sub='docking yapılmadı', v=-25.4, drug=True),
        dict(name='ESR2', sub='docking yapılmadı', v=-20.6, drug=True),
    ],
    barnote='Değerler yüzde; çubuklar SwissTargetPrediction’da her hedefin çıkma sıklığını gösterir, '
            'bağlanma skoru değildir.',
    simple=simple([
        ('Tümör asit üretir, CA IX bunu yönetir.', 'Enzim, hücre yüzeyinde durup karbondioksiti aside '
         'çevirir; tümör bu sayede kendi içini korur, dışını eritir.'),
        ('18 sorgum bileşiği bu enzimi işaret etti.', 'Zaten CA II ve CA XII için yapılan docking çok iyi '
         'skorlar verdi; CA IX aynı ailenin üyesi ve aktif bölgesi onlara çok benzer.'),
        ('Yine de "benziyor" kanıt değil.', 'Bu sayfada skor yok çünkü CA IX’a henüz docking yapılmadı. '
         'Yapılması diğerlerine göre kolay, çünkü yapı ve yöntem hazır.'),
    ]),
    see=simple([
        ('Gri küre çinko iyonu.', 'Enzimin motoru. Tepkime tam burada olur, inhibitörler de buraya tutunur.'),
        ('Turuncu molekül asetazolamid.', 'Yıllardır kullanılan gerçek bir ilaç; çinkoya doğrudan bağlanmış '
         'hâlde duruyor. CA II sayfasındaki kıyas ilacının ta kendisi.'),
        ('Koni şeklindeki cep.', 'Çinko, huni gibi daralan bir cebin dibinde; bir molekülün etkili olması için '
         'bu huniden geçip çinkoya ulaşması gerekir.'),
    ]),
    nxt=simple([
        ('Yapıyı hazırla.', 'Protein Preparation ile, CA II ve CA XII’de yapıldığı gibi.'),
        ('Grid’i asetazolamide göre kur ve tara.', 'Aynı kütüphane, aynı Glide SP ayarları.'),
        ('Üç izoformu yan yana koy.', 'CA II / CA XII / CA IX karşılaştırması, "seçicilik" iddiası için '
         'jürinin göreceği en güçlü tablo olur.'),
    ]),
    caveat='Projenin hedefi çift etkili (anti-kanser + kardiyoprotektif) bir aday olduğu için, CA IX’un '
           'eklenmesi tümör seçiciliği tarafını belirgin biçimde güçlendirir.',
)

NAV = {
    'caii': ('Karbonik anhidraz II', '../caii/'),
    'cox2': ('COX-2', '../cox2/'),
    'ca12': ('Karbonik anhidraz XII', '../ca12/'),
}


def build(tag, urls):
    p = PAGES[tag]
    h = BASE
    # results bölümünü değiştir
    start = h.index('    <div id="results" hidden>')
    end = h.index('</div>\n  </div>\n</section>\n\n<footer')
    h = h[:start] + NEW_RESULTS + '\n  ' + h[end:]
    h = h.replace('</style>', EXTRA_CSS + '</style>')
    # bu sayfalarda docking yok: üstteki rozeti düzelt
    h = h.replace('<span class="tag">Glide SP · gerçek sonuçlar</span>',
                  '<span class="tag">Docking yapılmadı</span>')
    h = h.replace('<b>DOCKING SONUÇLARI</b><em>Bu molekül proteine ne kadar iyi tutunuyor? '
                  'Bas, sade anlatımla gör.</em>',
                  '<b>SONUÇLAR</b><em>Bu protein neden seçildi, elimizde ne var, ne eksik? '
                  'Bas, sade anlatımla gör.</em>')
    nav = ''.join('<a href="%s">%s</a>' % (u, t) for k, (t, u) in NAV.items())
    nav += ''.join('<a href="%s">%s</a>' % (urls[k], PAGES[k]['h1']) for k in PAGES
                   if k != tag and urls.get(k))
    data = {
        'prot': p['prot'],
        'cofactors': p['cofactors'],
        'ligs': [{'file': f, 'label': l} for f, l in p['ligs']],
        'bars': p['bars'],
        'bins': [],
    }
    for k, v in [('__TITLE__', p['title']), ('__BADGE__', p['badge']), ('__PDB__', p['pdb']),
                 ('__H1__', p['h1']), ('__SUB__', p['sub']), ('__LEDE__', p['lede']),
                 ('__FACTS__', p['facts']), ('__SIMPLE__', p['simple']), ('__SEE__', p['see']),
                 ('__NEXT__', p['nxt']), ('__CAVEAT__', p['caveat']), ('__NMOL__', p['nmol']),
                 ('__BARNOTE__', p['barnote']), ('__NAV__', nav),
                 ('__DATA__', json.dumps(data, ensure_ascii=False))]:
        h = h.replace(k, v)
    # histogram kodu bu sayfalarda çalışmasın
    h = h.replace("const ro = new ResizeObserver(drawHist); ro.observe(svg);",
                  "if (svg) { const ro = new ResizeObserver(drawHist); ro.observe(svg); }")
    h = h.replace("if (!open) { drawHist();", "if (!open) { if (svg) drawHist();")
    # yüzde çubukları: skor yerine yüzde yazdır
    h = h.replace("<div class=\"sc\">${b.v.toFixed(2)}</div>",
                  "<div class=\"sc\">%${Math.abs(b.v).toFixed(1)}</div>")
    return h


if __name__ == '__main__':
    import sys
    urls = json.loads(sys.argv[1]) if len(sys.argv) > 1 else {}
    for tag, p in PAGES.items():
        d = '/home/user/art2/' + tag
        os.makedirs(d, exist_ok=True)
        html = build(tag, urls)
        assert '__' not in re.sub(r'__frameEmulator|__f', '', html), [x for x in re.findall(r'__[A-Z]+__', html)]
        open(d + '/index.html', 'w', encoding='utf-8').write(html)
        os.system('cp /home/user/art2/%s /home/user/art2/%s/' % (p['prot'], tag))
        for f, _ in p['ligs']:
            os.system('cp /home/user/art2/%s /home/user/art2/%s/' % (f, tag))
        print(d, len(html), os.listdir(d))
