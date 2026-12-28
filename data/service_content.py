"""Rich, unique SEO content for each of the 12 service detail pages."""

SERVICE_DETAILS: dict[str, dict] = {
    "klima-servisi": {
        "paragraphs": [
            (
                "İzmir'in uzun ve nemli yaz aylarında klimalar gün boyu yüksek yük altında çalışır. "
                "Düzenli bakım yapılmayan klimalarda iç ünite serpantini ve filtrelerde biriken toz, "
                "polen ve nem; hem soğutma performansını ciddi ölçüde düşürür hem de elektrik tüketimini "
                "artırır. Hira Teknik Servis olarak her marka split ve inverter klima için bakım, montaj, "
                "söküm ve arıza onarımı sağlıyoruz."
            ),
            (
                "Servis ekibimiz arızayı yalnızca tahmin ederek değil, basınç, akım ve sıcaklık ölçümleri "
                "yaparak net şekilde tespit eder. Onayınız olmadan hiçbir parça değişimi veya ek işlem "
                "uygulanmaz; yapılan tüm işçilikler servis garantimiz altındadır."
            ),
        ],
        "detailed_issues": [
            ("Klima Soğutmuyor veya Isıtmıyor", "Gaz eksikliği, kompresör kapasitörü, sensör veya dış ünite fan arızaları ölçümle tespit edilip giderilir."),
            ("İç Üniteden Su Akıtma", "Tıkanan drenaj hattı, eğim bozukluğu veya donma kaynaklı su damlatma sorunları kalıcı olarak çözülür."),
            ("Kötü Koku ve Bakteri Oluşumu", "Özel klima temizleme kimyasallarıyla serpantin, fan tamburu ve drenaj tavası hijyenik şekilde yıkanır."),
            ("Elektronik Kart ve Sensör Hataları", "Hata kodu veren, kendi kendine kapanan veya kumandayı algılamayan cihazlarda kart ve sensör onarımı yapılır."),
            ("Klima Montaj ve Yer Değişimi", "Doğru bakır borulama, vakumlama ve titreşimsiz konsol montajı ile yeni kurulum veya taşınma işlemleri yapılır."),
            ("Dış Ünite Ses ve Titreşim", "Fan pervanesi balans bozukluğu, takoz aşınması ve kompresör bağlantı sesleri giderilir."),
        ],
        "tips": [
            "İç ünite toz filtrelerini yaz sezonunda ayda bir ılık suyla yıkayıp kuruttuktan sonra takın.",
            "Klima bakımını yaz başlangıcında yılda en az 1 kez yaptırmak elektrik faturasında %15–20 tasarruf sağlar.",
            "Cihazı 18°C yerine 23–25°C aralığında çalıştırmak hem konforu korur hem kompresör ömrünü uzatır.",
            "Su damlatma veya alışılmadık ses fark ettiğinizde cihazı zorlamadan teknik destek alın.",
        ],
        "faqs": [
            ("İzmir'de klima bakımı yılda kaç kez yapılmalıdır?", "Yoğun kullanılan ev ve iş yeri klimalarında yılda en az 1 kez (tercihen yaz öncesi), hem ısıtma hem soğutmada kullanılan cihazlarda ise yılda 2 kez profesyonel bakım önerilir."),
            ("Klima montajı sırasında vakumlama yapıyor musunuz?", "Evet. Vakumlama yapılmadan devreye alınan klimalarda sistem içinde nem ve hava kalır; bu da verimi düşürür. Tüm montajlarda mutlaka vakum işlemi uyguluyoruz."),
            ("Klima bakımı ne kadar sürer ve ev kirlenir mi?", "Standart iç ve dış ünite temizliği ile basınç kontrolleri yaklaşık 45–60 dakika sürer. Koruyucu örtü ve kontrollü yıkama sayesinde duvar ve eşyalarınız kirlenmez."),
        ],
    },
    "kombi-servisi": {
        "paragraphs": [
            (
                "Kombi hem sıcak su hem de kış aylarında evin ısınması için kesintisiz güvenle çalışması "
                "gereken en kritik cihazdır. Bakımsız kombilerde yanma odasında biriken kurum, kirlenen "
                "filtreler ve basıncı düşen genleşme tankı; doğalgaz faturasının yükselmesine ve kış "
                "ortasında ani arızalara yol açar."
            ),
            (
                "Hira Teknik Servis olarak İzmir ve tüm ilçelerinde her marka yoğuşmalı ve konvansiyonel "
                "kombi için yıllık periyodik bakım, arıza tespiti ve garantili onarım hizmeti veriyoruz. "
                "Gaz emniyeti, su basıncı, pompa devri ve sensör değerlerini eksiksiz kontrol ederek "
                "cihazınızı güvenle teslim ediyoruz."
            ),
        ],
        "detailed_issues": [
            ("Ateşleme Yapmama ve Arıza Kodu", "İyonizasyon elektrodu, gaz valfi, prosestat ve anakart kaynaklı ateşleme hataları yerinde çözülür."),
            ("Sıcak Su Dalgalanması", "Bir ısınıp bir soğuyan musluk suyunda akış türbini, NTC sensörü ve plaka eşanjör kontrol edilir."),
            ("Su Basıncı Sürekli Düşüyor veya Yükseliyor", "Genleşme tankı havası ölçülür, emniyet ventili ve doldurma musluğu sızıntıları giderilir."),
            ("Petekler Isınmıyor", "Üç yollu vana motoru, sirkülasyon pompası ve tesisat filtresi temizlenip test edilir."),
            ("Kombi Gürültülü Çalışıyor", "Fan motoru rulmanı, pompa aşınması ve kireçlenmiş ana eşanjör kaynaklı sesler onarılır."),
            ("Yıllık Kış Öncesi Kombi Bakımı", "Yanma odası, brülör, baca sensörü, genleşme tankı ve dönüş filtresi kapsamlı bakımdan geçirilir."),
        ],
        "tips": [
            "Kombi su basıncını cihaz soğukken 1.2 – 1.5 bar aralığında tutun; sık düşüyorsa tesisatı kontrol ettirin.",
            "Kış başlamadan sonbaharda yapılan yıllık bakım, ani arızaları önler ve yakıt verimini artırır.",
            "Kombiyi sık sık tamamen kapatıp açmak yerine düşük ve sabit derecede çalıştırmak daha ekonomiktir.",
            "Kombinin altındaki vanaların tam açık olduğundan ve filtrelerin tıkalı olmadığından emin olun.",
        ],
        "faqs": [
            ("Kombi bakımında hangi işlemler yapılır?", "Yanma odası ve brülör temizliği, genleşme tankı hava basıncı ayarı, dönüş filtresi temizliği, fan ve pompa kontrolü, NTC sensör ölçümleri ve gaz kaçağı kontrolü yapılır."),
            ("Kombi basıncı neden sürekli düşer?", "Genellikle genleşme tankı havasının bitmesi, emniyet ventilinin su kaçırması veya petek tesisatında mikro sızıntı olması nedeniyle basınç düşer."),
            ("Aynı gün kombi tamiri yapıyor musunuz?", "Evet. İzmir genelinde kış aylarında mağduriyet yaşamamanız için arıza kayıtlarını önceliklendirerek aynı gün servis yönlendiriyoruz."),
        ],
    },
    "beyaz-esya-servisi": {
        "paragraphs": [
            (
                "Buzdolabı, çamaşır makinesi, bulaşık makinesi, kurutma makinesi ve ankastre mutfak "
                "cihazları ev yaşamının temelini oluşturur. Bu cihazlardan birinin arızalanması günlük "
                "düzeni anında aksatır. Hira Teknik Servis, İzmir genelinde her marka beyaz eşya için "
                "hızlı ve kalıcı yerinde teknik servis sunar."
            ),
            (
                "Cihazınızı gereksiz yere atölyeye taşımadan, çoğu arızayı donanımlı servis araçlarımızla "
                "evinizde çözüyoruz. Arıza tespiti sonrasında net fiyat bilgisi paylaşılır ve onayınız "
                "alındıktan sonra garantili onarım gerçekleştirilir."
            ),
        ],
        "detailed_issues": [
            ("Elektronik Kart ve Program Arızaları", "Hiç açılmayan, program atlayan veya hata kodu veren cihazlarda kart ve kablolama testi yapılır."),
            ("Su Alma ve Boşaltma Sorunları", "Ventil, tahliye pompası, hortum tıkanıklığı ve su seviye sensörü arızaları giderilir."),
            ("Isıtma ve Soğutma Kayıpları", "Rezistans, termostat, kompresör ve gaz devresi problemlerinde profesyonel müdahale sağlanır."),
            ("Yüksek Ses ve Titreşim", "Rulman, amortisör, fan motoru ve denge ayağı sorunları tespit edilip yenilenir."),
            ("Kapak, Conta ve Kilit Değişimi", "Sızıntı veya ısı kaybına yol açan yıpranmış kapı lastikleri ve kilit mekanizmaları değiştirilir."),
            ("Periyodik Performans Bakımı", "Cihaz ömrünü uzatan kireç, filtre ve kondenser temizliği yapılır."),
        ],
        "tips": [
            "Beyaz eşyalarınızı voltaj dalgalanmalarından korumak için akım korumalı priz kullanın.",
            "Çamaşır ve bulaşık makinelerinde filtre temizliğini ihmal etmemek pompa ömrünü iki katına çıkarır.",
            "Cihazdan yanık kokusu, su sızıntısı veya anormal ses geldiğinde fişi çekip teknik servis çağırın.",
        ],
        "faqs": [
            ("Hangi beyaz eşya markalarına hizmet veriyorsunuz?", "Bağımsız özel teknik servis olarak piyasada yaygın kullanılan tüm yerli ve yabancı beyaz eşya markalarının tamir ve bakımını yapıyoruz."),
            ("Onarım evde mi yapılıyor?", "Arızaların büyük çoğunluğu yerinde, aynı gün içerisinde tamamlanır. Atölye gerektiren özel kart veya kazan işlemlerinde bilgi verilerek süreç şeffaf yürütülür."),
            ("Değişen parçalarda garanti var mı?", "Evet. Değiştirilen parçalar ve yapılan teknik işçilik Hira Teknik Servis garantisi altındadır."),
        ],
    },
    "petek-temizligi": {
        "paragraphs": [
            (
                "Kalorifer tesisatında yıllar içinde biriken kireç, pas, balçık ve çamur tortuları "
                "peteklerin alt kanallarını tıkayarak sıcak su dolaşımını engeller. Sonuç olarak kombi "
                "yüksek derecede çalışsa bile odalar yeterince ısınmaz ve doğalgaz faturası gereksiz yere "
                "artar. Makineli petek temizliği ile tesisatınız ilk günkü akışkanlığına kavuşur."
            ),
            (
                "Hira Teknik Servis olarak İzmir genelinde petekleri yerinden sökmeden, özel basınçlı "
                "yıkama makinesi ve tesisata zarar vermeyen koruyucu kimyasallarla evi kirletmeden "
                "temizlik yapıyoruz. İşlem sonunda tüm peteklerin havası alınır ve reglaj dengesi ayarlanır."
            ),
        ],
        "detailed_issues": [
            ("Peteklerin Altı Soğuk Üstü Sıcak", "Alt kanallarda biriken tortu ve çamur çift yönlü darbeli yıkama ile tamamen tahliye edilir."),
            ("Uzak Odalardaki Petekler Isınmıyor", "Tesisat tıkanıklığı açılır ve tüm odalara eşit sıcaklık gitmesi için reglaj ayarı yapılır."),
            ("Yüksek Doğalgaz Faturası", "Temizlenen tesisatta su daha hızlı dolaşır; kombi daha düşük derecede aynı ısıyı sağlar."),
            ("Kombi Filtresi Çabuk Tıkanıyor", "Tesisat içindeki pas ve tortu temizlendiği için kombi pompası ve eşanjörü korunur."),
            ("Hava Alma ve Vana Kontrolü", "İşlem sonrası tüm purjörlerden hava alınır, sıkışmış termostatik ve köşe vanalar kontrol edilir."),
        ],
        "tips": [
            "Makineli petek temizliğini ortalama 2 yılda bir yaptırmak kombi ömrünü uzatır ve yakıttan tasarruf sağlar.",
            "Peteklerin önünü kalın perde veya koltukla kapatmak ısının odaya yayılmasını ciddi oranda azaltır.",
            "Kombi bakımı ile petek temizliğini aynı gün yaptırmak kışa en yüksek verimle girmenizi sağlar.",
        ],
        "faqs": [
            ("Petek temizliği sırasında ev kirlenir mi?", "Hayır. Temizlik genellikle banyodaki havlupan veya tek bir bağlantı noktasından kapalı devre makineyle yapılır; kirli su doğrudan gidere tahliye edilir."),
            ("İşlem ne kadar sürer?", "Dairedeki petek sayısına göre genellikle 1 – 1,5 saat içerisinde temizlik, durulama, koruyucu ekleme ve hava alma tamamlanır."),
            ("Petek temizliği ne kadar tasarruf sağlar?", "Tıkalı bir tesisat temizlendiğinde ısınma süresi kısalır ve kullanıma bağlı olarak doğalgaz tüketiminde %15–25'e varan verim artışı elde edilir."),
        ],
    },
    "camasir-makinesi-servisi": {
        "paragraphs": [
            (
                "Çamaşır makinesinin sıkmaması, su boşaltmaması veya çalışırken aşırı gürültü çıkarması "
                "evde büyük bir aksaklığa yol açar. Hira Teknik Servis olarak İzmir'in tüm ilçelerinde "
                "her marka çamaşır makinesinin mekanik ve elektronik arızalarını aynı gün yerinde tespit "
                "ediyor ve garantili olarak onarıyoruz."
            ),
            (
                "Rulman sesi, amortisör aşınması, tahliye pompası tıkanıklığı, kapı kilidi veya anakart "
                "arızalarında doğru yedek parça seçimiyle makinenizin uzun yıllar sorunsuz çalışmasını "
                "sağlıyoruz."
            ),
        ],
        "detailed_issues": [
            ("Sıkma Yapmama ve Programda Takılma", "Motor kömürü, tako sensörü, tahliye pompası ve kart kontrolleri yapılarak sorun giderilir."),
            ("Su Boşaltmama ve Altından Su Akıtma", "Pompa motoru, körük lastiği, kelepçe ve hortum bağlantıları kontrol edilip yenilenir."),
            ("Yüksek Ses ve Sarsıntı", "Kazan rulmanı, keçe ve aşınmış amortisörler değiştirilerek sessiz çalışma sağlanır."),
            ("Kapak Açılmıyor veya Kilitlenmiyor", "PTC kapı kilidi, menteşe ve kilit dili arızaları hızlıca değiştirilir."),
            ("Suyu Isıtmama", "Kireçlenmiş rezistans ve NTC ısı sensörü ölçülerek yenilenir."),
        ],
        "tips": [
            "Makineyi kapasitesinin üzerinde doldurmak rulman ve amortisörlerin erken aşınmasına yol açar.",
            "Alt ön kapaktaki pompa filtresini 2 ayda bir temizleyerek bozuk para ve lif birikimini önleyin.",
            "Her yıkama sonrası kapak lastiğini silip kapağı hafif aralık bırakmak küf ve koku oluşumunu engeller.",
        ],
        "faqs": [
            ("Çamaşır makinesi neden sıkmaya geçmiyor?", "En yaygın nedenler tahliye pompasının suyu tam boşaltamaması, dengesiz yük, motor kömürü bitmesi veya elektronik kart arızasıdır."),
            ("Kazan vuruntu ve yüksek ses neden olur?", "Genellikle amortisörlerin zayıflaması veya kazan rulmanlarının dağılması nedeniyle sıkma sırasında uçak sesi gibi gürültü oluşur."),
            ("Aynı gün servis geliyor mu?", "Evet. İzmir merkez ve çevre ilçelerde gün içinde servis ekibimizi yönlendiriyoruz."),
        ],
    },
    "bulasik-makinesi-servisi": {
        "paragraphs": [
            (
                "Bulaşıkların lekeli, yağlı veya ıslak çıkması; makinenin su almaması ya da altından su "
                "kaçırması en sık karşılaşılan bulaşık makinesi problemleridir. İzmir genelinde her marka "
                "bulaşık makinesi için yerinde teknik servis ve garantili onarım sunuyoruz."
            ),
            (
                "Sirkülasyon motoru, ısıtıcı blok, su sayacı, ventil ve elektronik kart arızalarını "
                "doğru ölçüm ekipmanlarıyla tespit ederek makinenizi gereksiz parça masrafı çıkarmadan "
                "onarırız."
            ),
        ],
        "detailed_issues": [
            ("Bulaşıkları Temiz Yıkamıyor", "Sirkülasyon pompası basıncı, tıkalı pervane kolları ve ısıtma sistemi kontrol edilir."),
            ("Suyu Isıtmıyor ve Kurutmuyor", "Rezistans, ısıtıcı rölesi ve NTC sensörü ölçülerek arızalı parça yenilenir."),
            ("Su Almıyor veya Program Başlamıyor", "Su giriş ventili, aquastop hortum ve akış sayacı test edilir."),
            ("Alt Kısımdan Su Sızıntısı", "Kapı alt contası, pompa keçesi ve taşma şamandırası kontrol edilip onarılır."),
            ("Deterjan Kapağı Açılmıyor", "Deterjan kutusu mekanizması ve bobin arızaları giderilir."),
        ],
        "tips": [
            "Alt süzgeç filtresini haftada bir durulayarak yemek artıklarının pompaya gitmesini önleyin.",
            "İzmir'in kireçli şebeke suyuna karşı makine tuzu ve parlatıcı ayarını düzenli kontrol edin.",
            "Ayda bir boş makinede yüksek ısıda makine temizleyici çalıştırmak yağ birikimini önler.",
        ],
        "faqs": [
            ("Bulaşık makinesi neden suyu ısıtmıyor?", "Rezistans arızası, NTC sıcaklık sensörü bozulması veya anakart üzerindeki ısıtma rölesinin yanması en sık sebeplerdir."),
            ("Makine su boşaltmıyor ve hata veriyor, ne yapmalıyım?", "Önce iç filtreyi kontrol edin; sorun devam ediyorsa tahliye pompası tıkanmış veya arızalanmış olabilir. Yerinde hızlıca çözüyoruz."),
            ("Onarım garantili mi?", "Evet. Değişen tüm parçalar ve işçilik servis garantisi kapsamındadır."),
        ],
    },
    "buzdolabi-servisi": {
        "paragraphs": [
            (
                "Buzdolabı arızaları özellikle İzmir'in sıcak yaz günlerinde gıdaların hızla bozulmasına "
                "yol açtığı için acil müdahale gerektirir. Hira Teknik Servis, No-Frost ve statik her "
                "marka buzdolabı ile derin dondurucular için uzman soğutma servisi sunar."
            ),
            (
                "Alt bölmenin soğutmaması, üstte aşırı karlanma, kompresörün devreye girmemesi veya gaz "
                "eksikliği gibi teknik soğutma arızalarında doğru teşhisle kalıcı çözüm üretiyoruz."
            ),
        ],
        "detailed_issues": [
            ("Alt Bölme Soğutmuyor, Üst Donduruyor", "No-Frost hava kanalı buzlanması, defrost rezistansı, termik sigorta veya fan motoru onarılır."),
            ("Hiç Soğutmama ve Motor Arızası", "Kompresör, kalkış rölesi, termik ve inverter kart ölçümleri yapılır."),
            ("Aşırı Karlanma ve Su Akıtma", "Tıkanan defrost drenaj hattı açılır ve yıpranmış kapı contaları yenilenir."),
            ("Gaz Kaçağı ve Gaz Dolumu", "Kaçak testi, vakumlama ve cihaza uygun soğutucu gaz (R600a / R134a) dolumu yapılır."),
            ("Sesli Çalışma ve Alarm Uyarısı", "Fan pervanesi, sensör ve elektronik kontrol kartı arızaları giderilir."),
        ],
        "tips": [
            "Buzdolabının arka ve yan yüzeylerinde hava sirkülasyonu için en az 5–8 cm boşluk bırakın.",
            "Kapı contası tam kapanmıyorsa içeri giren sıcak hava hem buzlanma hem yüksek elektrik tüketimi yaratır.",
            "Sıcak tencereleri oda sıcaklığına gelmeden buzdolabına koymamak kompresör ömrünü korur.",
        ],
        "faqs": [
            ("Buzdolabının üstü donduruyor ama altı neden soğutmuyor?", "No-Frost buzdolaplarında genellikle defrost sisteminin buz çözememesi, hava kanallarının donması veya soğutma fanının durması buna sebep olur."),
            ("Buzdolabı gazı biter mi?", "Kapalı devre olduğu için normalde gaz eksilmez; soğutma kaybı varsa sistemde mikro bir kaçak vardır. Önce kaçağı giderip sonra vakumlayarak gaz basıyoruz."),
            ("Acil buzdolabı servisi var mı?", "Evet. Gıdalarınızın bozulmaması için İzmir içinde buzdolabı arızalarına öncelikli aynı gün servis sağlıyoruz."),
        ],
    },
    "kurutma-makinesi-servisi": {
        "paragraphs": [
            (
                "Isı pompalı ve kondenserli kurutma makineleri zaman içinde iç hava kanallarında ve "
                "kondenser peteklerinde yoğun tüy ve hav biriktirir. Bu birikim kurutma süresinin "
                "uzamasına, çamaşırların nemli kalmasına ve cihazın aşırı ısınarak arızaya geçmesine "
                "neden olur."
            ),
            (
                "İzmir genelinde her marka kurutma makinesi için ısıtmama, sensör, kayış, su pompası "
                "ve profesyonel iç bakım/temizlik hizmeti sunuyoruz."
            ),
        ],
        "detailed_issues": [
            ("Çamaşırlar Nemli Kalıyor / Isıtmıyor", "Isı pompası, rezistans, termostat ve nem sensörü kontrolleri yapılır."),
            ("Su Haznesi Dolu Uyarısı", "Tahliye pompası, şamandıra ve hortum tıkanıklıkları temizlenip onarılır."),
            ("Tambur Dönmüyor", "Kopan tambur kayışı, gergi kasnağı ve motor kapasitörü değiştirilir."),
            ("İç Kondenser ve Kanal Temizliği", "Derinlemesine hav ve tüy temizliği ile kurutma süresi ve enerji tüketimi normale döner."),
            ("Yüksek Ses ve Sürtünme", "Tambur keçesi, tekerlek rulmanları ve fan pervanesi yenilenir."),
        ],
        "tips": [
            "Kapak tüy filtresini her kurutma sonrası temizleyin; dolan filtre enerji tüketimini hızla artırır.",
            "Kondenser ve alt sünger filtreyi üretici talimatına göre düzenli yıkayıp kurutarak takın.",
            "Kurutma süresi normalden 2 kat uzun sürmeye başladıysa iç kanal temizliği zamanı gelmiştir.",
        ],
        "faqs": [
            ("Kurutma makinesi neden çamaşırları kurutmuyor?", "Tıkalı kondenser ve hava kanalları, arızalı nem sensörü veya ısıtma/ısı pompası problemleri en yaygın nedenlerdir."),
            ("Su haznesi boş olduğu halde dolu uyarısı veriyor, neden?", "Alt haznedeki tahliye pompası tüy birikimi nedeniyle tıkanmış veya pompa motoru arızalanmış olabilir."),
            ("Kurutma makinesi iç temizliği yapıyor musunuz?", "Evet. Cihazın gövdesini açarak kondenser, pompa yuvası ve tüm hava kanallarını profesyonel şekilde temizliyoruz."),
        ],
    },
    "firin-servisi": {
        "paragraphs": [
            (
                "Ankastre veya solo fırınınızın altı pişirip üstü pişirmemesi, hiç ısınmaması, sigorta "
                "attırması veya kapağının tam kapanmaması hem mutfak düzenini bozar hem güvenlik riski "
                "oluşturur. İzmir genelinde her marka fırın için hızlı ve güvenli onarım hizmeti veriyoruz."
            ),
            (
                "Rezistans, turbo fan motoru, termostat, komütatör şalter ve kapak menteşe/conta "
                "değişimlerinde kaliteli parçalar kullanarak cihazınızı test edip teslim ediyoruz."
            ),
        ],
        "detailed_issues": [
            ("Alt veya Üst Rezistans Isıtmıyor", "Yanmış rezistanslar ölçümle belirlenip cihaz modeline uygun yeni parça ile değiştirilir."),
            ("Fırın Sigorta Attırıyor", "Kaçak yapan rezistans, klemens veya kablo izolasyonu güvenli şekilde yenilenir."),
            ("Eşit Pişirmeme ve Turbo Fan Arızası", "Turbo fan motoru ve ısı sensörü (termostat) kalibrasyonu yapılır."),
            ("Kapak Tam Kapanmıyor / Isı Kaçırıyor", "Gevşeyen menteşeler ve yıpranmış kapak contaları değiştirilir."),
            ("Zamanlayıcı ve Dokunmatik Panel Sorunu", "Saat/timer modülü ve elektronik kontrol kartı onarılır."),
        ],
        "tips": [
            "Fırın içini temizlerken rezistans ve fan üzerine doğrudan aşırı su veya ağır kimyasal sıkmayın.",
            "Sigorta attıran bir fırını tekrar tekrar çalıştırmak yerine elektrik kaçağı için servis çağırın.",
            "Kapak camı veya menteşesi gevşediyse ısı kaybı ve cam çatlamasını önlemek için erken müdahale ettirin.",
        ],
        "faqs": [
            ("Fırın çalışırken neden sigorta attırır?", "En sık neden alt, üst veya turbo rezistansın zamanla gövdeye elektrik kaçağı yapmasıdır. Ölçümle arızalı rezistans tespit edilip değiştirilir."),
            ("Fırının sadece üstü kızarıyor altı pişmiyor, sebebi nedir?", "Alt rezistans yanmış veya komütatör şalterin ilgili kontağı arızalanmış olabilir."),
            ("Ankastre fırınlar yerinde tamir ediliyor mu?", "Evet. Ankastre fırını dolabından hasarsız şekilde çıkarıp arızayı yerinde gideriyor ve tekrar monte ediyoruz."),
        ],
    },
    "ocak-servisi": {
        "paragraphs": [
            (
                "Gazlı, cam yüzeyli veya elektrikli ankastre ocaklarda yapılacak her işlem doğrudan ev "
                "güvenliğini ilgilendirir. Ateşleme yapmayan, düğmeyi bırakınca alevi sönen veya düzensiz "
                "yanan ocaklara İzmir genelinde uzman ve güvenli teknik servis sağlıyoruz."
            ),
            (
                "Termokupl (gaz emniyet ventili), çakmak bujisi, ateşleme trafosu, gaz musluğu ve "
                "doğalgaz–LPG meme dönüşümü işlemlerini gaz kaçağı testleriyle birlikte eksiksiz "
                "gerçekleştiriyoruz."
            ),
        ],
        "detailed_issues": [
            ("Düğmeyi Bırakınca Alev Sönüyor", "Arızalı termokupl veya gaz emniyet bobini değiştirilerek güvenli yanma sağlanır."),
            ("Çakmak Ateşleme Yapmıyor", "Ateşleme trafosu, çakmak bujisi ve düğme altı mikro şalterler yenilenir."),
            ("Sarı Alev ve Tencere Kararması", "Brülör ve enjektör (meme) temizliği ile doğru hava-gaz karışımı ayarlanır."),
            ("Doğalgaz – LPG Dönüşümü", "Uygun çaplı enjektör değişimi, kısık alev ayarı ve köpüklü/dedektörlü kaçak testi yapılır."),
            ("Düğme Sıkışması ve Musluk Arızası", "Yağlanıp sertleşen ocak muslukları temizlenir veya güvenli yenisiyle değiştirilir."),
        ],
        "tips": [
            "Ocak temizliği sırasında çakmak bujilerine ve düğme altlarına su kaçmamasına dikkat edin.",
            "Gaz kokusu hissederseniz ocak vanasını kapatıp ortamı havalandırın ve elektrik düğmelerine dokunmayın.",
            "Tencerelerin altı isleniyorsa brülör kapaklarının tam oturduğunu kontrol edin; düzelmezse servis alın.",
        ],
        "faqs": [
            ("Ocak yanıyor ama düğmeyi bırakınca neden sönüyor?", "Ocaktaki gaz emniyet sisteminin parçası olan termokupl ısıyı algılayamadığında gazı keser. Termokupl değişimi ile sorun kalıcı çözülür."),
            ("Doğalgazdan tüpe veya tüpten doğalgaza dönüşüm yapıyor musunuz?", "Evet. Tüm gözlerin enjektör memelerini değiştirip alev ayarını ve gaz kaçağı kontrolünü yapıyoruz."),
            ("Cam ocaklarda çakmak sürekli tık tık atıyor, neden?", "Genellikle temizlik sırasında düğme altındaki ateşleme switch'ine su veya nem kaçması nedeniyle kısa devre oluşur."),
        ],
    },
    "davlumbaz-servisi": {
        "paragraphs": [
            (
                "Mutfaktaki yemek kokusunu, buharı ve yağı dışarı atamayan ya da çalışırken aşırı uğultu "
                "çıkaran davlumbazlar mutfak konforunu ciddi biçimde düşürür. İzmir genelinde her marka "
                "duvar tipi, eğimli cam ve sürgülü aspiratör/davlumbaz için teknik servis veriyoruz."
            ),
            (
                "Motor arızası, tuş takımı ve dokunmatik panel sorunları, aydınlatma LED/trafo değişimi "
                "ve baca bağlantı kontrollerinde hızlı ve temiz çözüm sunuyoruz."
            ),
        ],
        "detailed_issues": [
            ("Çekiş Gücü Çok Düşük", "Motor kapasitörü, yağlanmış fan pervanesi ve daralmış/tıkanmış baca hattı kontrol edilir."),
            ("Motor Çalışmıyor veya Uğultu Yapıyor", "Davlumbaz motoru ve kademe hız kontrol devresi test edilip onarılır."),
            ("Tuş Takımı ve Dokunmatik Panel Arızası", "Buhar ve yağ nedeniyle basmayan tuşlar veya kart arızaları giderilir."),
            ("Aydınlatma Lambaları Yanmıyor", "LED modül, halojen duy ve aydınlatma trafosu değiştirilir."),
            ("Karbon ve Metal Filtre Desteği", "Bacalı ve bacasız kullanıma uygun filtre kontrolleri ve yönlendirme yapılır."),
        ],
        "tips": [
            "Alüminyum yağ filtrelerini ayda bir yıkamak motorun yağlanmasını ve çekiş kaybını önler.",
            "Bacasız (karbon filtreli) davlumbazlarda karbon filtreleri ortalama 6 ayda bir yenileyin.",
            "Yemeğe başlamadan 2 dakika önce davlumbazı düşük kademede açmak koku yayılımını azaltır.",
        ],
        "faqs": [
            ("Davlumbaz çalışıyor ama kokuyu neden çekmiyor?", "Yağlanmış filtreler, baca borusunda daralma/çıkma, geri dönüş klapesinin sıkışması veya motor güç kaybı çekişi düşürür."),
            ("Dokunmatik tuşlar basmıyor, tamir edilir mi?", "Evet. Tuş takımı modülü veya kontrol kartı onarımı/değişimi yerinde yapılabilmektedir."),
            ("Aynı gün servis imkanı var mı?", "Evet. İzmir'in tüm ilçelerinde randevulu aynı gün servis sağlıyoruz."),
        ],
    },
    "klima-gaz-dolumu": {
        "paragraphs": [
            (
                "Klimanız çalışıyor fakat odayı eskisi kadar serinletmiyor, borularda buzlanma oluşuyor "
                "veya dış ünite sürekli devrede kalıyorsa soğutucu akışkan (gaz) seviyesi düşmüş olabilir. "
                "Ancak eksilen gazın sebebini bulmadan sadece gaz eklemek geçici bir çözümdür."
            ),
            (
                "Hira Teknik Servis olarak İzmir genelinde önce basınç ve kaçak kontrolü yapıyor, sızıntı "
                "varsa rekor veya kaynak noktasını onarıyor, ardından profesyonel vakumlama ile cihazınızın "
                "etiket değerine uygun R32 veya R410A gaz dolumunu eksiksiz gerçekleştiriyoruz."
            ),
        ],
        "detailed_issues": [
            ("Basınç ve Kaçak Kontrolü", "Manifold saatleri ve kaçak testiyle gaz kaybının kaynağı net şekilde tespit edilir."),
            ("Rekor ve Vana Sızıntı Onarımı", "Gevşemiş havşa bağlantıları ve vana iğneleri yenilenerek tekrar gaz kaçırması önlenir."),
            ("Profesyonel Vakumlama", "Sistemdeki nem ve hava tamamen boşaltılarak maksimum soğutma verimi sağlanır."),
            ("R32 ve R410A Klima Gaz Dolumu", "Yeni nesil inverter ve split klimalara uygun gaz türü net gramajla basılır."),
            ("Performans ve Sıcaklık Ölçümü", "Dolum sonrası üfleme sıcaklığı ve çalışma akımı ölçülerek cihaz test edilir."),
        ],
        "tips": [
            "Klima gazı kapalı sistemdir; her yaz gaz bitiyorsa mutlaka kaçak tespiti yaptırın.",
            "Eksik gazla uzun süre çalışan klimada kompresör aşırı ısınır ve yüksek maliyetli arızaya yol açar.",
            "Gaz dolumu ile birlikte iç-dış ünite bakımını yaptırmak soğutma verimini en üst seviyeye çıkarır.",
        ],
        "faqs": [
            ("Klima gazı normalde biter mi?", "Hayır. Klima tesisatı kapalı devre çalışır. Gaz azalmışsa boru rekorlarında, vanalarda veya serpantin üzerinde mutlaka bir sızıntı vardır."),
            ("R32 ve R410A gaz farkı nedir?", "Her klimanın kompresörü ve yağı belirli bir gaz tipine göre üretilir. Cihaz etiketinde yazan gaz türü dışında dolum yapılmaz."),
            ("Klima gaz dolumu ne kadar sürer?", "Kaçak kontrolü, vakumlama, gaz dolumu ve üfleme testi dahil ortalama 45–60 dakika içinde tamamlanır."),
        ],
    },
}
