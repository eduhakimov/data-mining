# -*- coding: utf-8 -*-
FAN = {
    "nom": "Data warehousing and data mining",
    "kod": "DWDM2106",
    "yonalish": "70610101 – Kompyuter tizimlari va ularning dasturiy ta’minoti",
    "shakl": "kunduzgi",
    "kurs": "1-kurs (magistratura)", "semestr": "2-semestr", "kredit": 6,
    "soat": "180 soat: 30 soat ma’ruza, 42 soat amaliy, 108 soat mustaqil ta’lim",
    "manba": r"D:\Bahtiyor\Saytlar\_fan_dasturlari\Fan dasturlari\1-kurs kunduzgi\Data warehousing and data mining.pdf",
    "tuzuvchi": "M.Mirzaaxmedov",
    "maqsad": "“Data warehousing and data mining” fani magistrantlarni nazariy bilimlar, amaliy ko‘nikmalar, zamonaviy axborot texnologiyalari asosida o‘rganilayotgan predmet soha haqida ma’lumotlarga intellektual ishlov berish va ularni izlash, to‘plash, saralash, klassifikatsiyalash, taqsimlash kabi masalalarni yechishda intellektual yondashuvlarni va ulardan foydalanishni shakllantirish vazifalarini bajaradi.",
}
AMALIY_TUR = "amaliy"
MARUZA = [
    (2, "Data Warehousing and Data Mining faniga kirish.", [
        "Data Warehousing and Data Mining tushunchasi, maqsadi va vazifalari.",
        "Ma’lumotlar tahliliga bo‘lgan ehtiyoj va uning rivojlanish bosqichlari.",
        "Tabiiy, yarim strukturali va murakkab ma’lumotlar bilan ishlash. [1,2,3,4]",
    ]),
    (2, "Intellektual tahlilda qo‘llaniladigan asosiy sohalar.", [
        "Statistika, mashinaviy o‘rganish va ma’lumotlar bazasi bilan bog‘liqlik.",
        "Sun’iy intellekt, ehtimollik nazariyasi va informatikaning roli.",
        "Intellektual tahlilning multidisplinar mohiyati. [2,3,4,5]",
    ]),
    (2, "Ma’lumotlarni to‘plash va saqlash muhitlari.", [
        "Ma’lumotlar manbalari va ularning turlari (sensor, loglar, tranzaksiyalar).",
        "Ma’lumotlar bazalari va saqlash tizimlari (DBMS, NoSQL, Hadoop).",
        "Real vaqtli va batch rejimidagi ma’lumot yig‘ish. [3,4,6]",
    ]),
    (2, "Ma’lumotlarni dastlabki qayta ishlash.", [
        "Ma’lumotlarni tozalash, anomaliyalarni aniqlash.",
        "Bo‘sh qiymatlarni to‘ldirish, kodlash, normalizatsiya qilish.",
        "Transformatsiya va xususiyatlarni tanlash. [4,5,6]",
    ]),
    (2, "Ma’lumotlarni integratsiyasi va siqish.", [
        "Ko‘p manbali ma’lumotlarni birlashtirish usullari.",
        "ETL jarayoni va Data Pipeline tushunchasi.",
        "Ma’lumotni siqish va xotira samaradorligi. [3,4,5,6]",
    ]),
    (2, "Ma’lumotlar ombori (Data Warehouse) tushunchasi.", [
        "OLTP va OLAP tizimlari o‘rtasidagi farqlar.",
        "Ma’lumotlar ombori arxitekturasi (ODS, staging area, data mart).",
        "Operatsion vs analitik ma’lumotlar ishlovlari. [4,5,6,7]",
    ]),
    (2, "Ma’lumotlarni intellektual tahlil qilishda OLAP texnologiyasining qo‘llash va ko‘p o‘lchovli tahlil.", [
        "OLAP operatsiyalari: drill-up, slice, dice, roll-up.",
        "Ma’lumotlar kubi (data cube) va dimension modellash.",
        "OLAP va BI tizimlar integratsiyasi. [6,7,8]",
    ]),
    (2, "Ma’lumotlar hajmini samarali hisoblash.", [
        "Cube hajmini kamaytirish usullari.",
        "Apex Cuboid va BUC algoritmi asoslari.",
        "Iceberg va lattice modeli. [2,3,4]",
    ]),
    (2, "Ma’lumotlarning o‘xshashligi, assotsiatsiya va korrelyatsion tahlil.", [
        "Tez-tez uchraydigan elementlar to‘plami (frequent itemsets).",
        "Assotsiatsiya qoidalari va Apriori algoritmi.",
        "Korrelatsiya tahlili va ularning vizual ifodasi. [1,2,6,7]",
    ]),
    (2, "Ma’lumotlarni intellektual tahlil qilishda tasniflash va bashoratlash modellari.", [
        "Qaror daraxti, SVM, K-eng yaqin qo‘shnilar (K-NN), logistika regressiyasi, chiziqli va polynomial regressiya modellaridan foydalangan holda ma’lumotlarni tasniflash va bashorat qilish. [1,2]",
    ]),
    (2, "Ma’lumotlarni intellektual tahlil qilishda klasterlash usullari va ma’lumot segmentatsiyasi.", [
        "Klasterlashning nazoratsiz tabiatidagi afzalliklari.",
        "K-means, Hierarchical, DBSCAN algoritmlari.",
        "Klasterlar sonini aniqlash va visual tahlil. [3,4]",
    ]),
    (2, "Intellektual tahlil oqimi va real vaqtli ishlovlar.", [
        "Data Stream tahlili va oqimli ma’lumotlar.",
        "Intellektual tahlil jarayonlari: CRISP-DM, KDD.",
        "Real-time monitoring va avtomatik model yangilash. [3,4,7,8]",
    ]),
    (2, "Vaqt qatorlari va dinamik tahlil.", [
        "Trend, mavsumiylik, tasodifiy komponentlar.",
        "ARIMA, Prophet, LSTM asosida prognozlash.",
        "Tahlil natijalarini vaqt o‘qi bo‘yicha vizualizatsiya qilish. [4,5]",
    ]),
    (2, "Grafik ma’lumotlar va ijtimoiy tarmoq tahlili.", [
        "Subgraf, markazlik, yaqinlik va klaster koeffitsienti.",
        "Foydalanuvchi xatti-harakatini ijtimoiy grafda modellashtirish.",
        "Tarmoq topologiyasi va ta’sirchanlik ko‘rsatkichlari. [1,2,7,8]",
    ]),
    (2, "Intellektual tahlil ilovalari, platformalari va prototiplari.", [
        "KNIME, RapidMiner, Python, Power BI, AutoML kabi vositalar.",
        "Telekom, sog‘liqni saqlash, moliya, savdo va sanoatda qo‘llanilishi.",
        "Ilmiy prototiplar: Monte-Karlo, churn modeli, tavsiyalar tizimi. [3,4,8]",
    ]),
]
AMALIY = [
    (2, "Ma’lumotlar ombori va Data Mining muhitini sozlash va ma’lumotlar bilan ishlash"),
    (2, "Ma’lumotlarni intellektual tahlil qilish sohalari bo‘yicha amaliy masalalarni yechish"),
    (2, "Ma’lumotlarni to‘plash, yuklash va turli manbalardan birlashtirish"),
    (2, "Ma’lumotlarni dastlabki qayta ishlash va tozalash"),
    (2, "Ma’lumotlarni integratsiyalash va transformatsiya qilish"),
    (2, "Ma’lumotlar omborini loyihalash va yulduzsimon sxema (Star Schema) yaratish"),
    (2, "OLAP kubini yaratish va ko‘p o‘lchovli ma’lumotlarni tahlil qilish"),
    (2, "Katta hajmdagi ma’lumotlarni qayta ishlash va samarali hisoblash"),
    (2, "Ma’lumotlar o‘xshashligini aniqlash va korrelyatsion tahlilni amalga oshirish"),
    (2, "Assotsiativ qoidalarni aniqlash va Apriori algoritmidan foydalanish"),
    (2, "Ma’lumotlarni tasniflash: Decision Tree va K-Nearest Neighbors algoritmlari"),
    (2, "Bashoratlash modellarini yaratish va model aniqligini baholash"),
    (2, "K-means algoritmi yordamida ma’lumotlarni klasterlash"),
    (2, "Ma’lumotlarni segmentatsiyalash va klasterlash natijalarini vizuallashtirish"),
    (2, "Real vaqt rejimida ma’lumotlarni yig‘ish va intellektual tahlil qilish"),
    (2, "Vaqt qatorlarini shakllantirish va dinamik ma’lumotlarni tahlil qilish"),
    (2, "Vaqt qatorlari asosida prognozlash modelini yaratish"),
    (2, "Grafik ma’lumotlarni modellashtirish va grafiklar asosida tahlil qilish"),
    (2, "Ijtimoiy tarmoqlar ma’lumotlarini tahlil qilish va foydalanuvchilar o‘rtasidagi bog‘lanishlarni aniqlash"),
    (2, "Data Mining natijalarini grafik vizualizatsiya qilish va interaktiv dashboard yaratish"),
    (2, "Data Warehousing va Data Mining asosida intellektual tahlil loyihasini ishlab chiqish"),
]
MUSTAQIL = [
    (5, "Data Warehousing tushunchasi va uning asosiy komponentlarini o‘rganish va tahlil qilish."),
    (5, "OLTP va OLAP tizimlari o‘rtasidagi farqlarni taqqoslash"),
    (5, "Data mart va data warehouse: o‘xshash va farqli jihatlarni tahlil qilish."),
    (5, "ETL (Extract, Transform, Load) jarayonining bosqichlari va vositalari o‘rganish."),
    (5, "Ma’lumotlar omborini loyihalashning yulduz (Star schema) modelini ishlab chiqish."),
    (5, "Snowflake schema va Galaxy schema: afzalliklari va qo‘llanishini amalda qo‘llash."),
    (5, "Data warehouse arxitekturasi (tugallanmagan, ikki darajali va uch darajali) ishlab chiqish."),
    (5, "Metadata boshqaruvi va uning data warehousingning amaliy tadbiq etish."),
    (5, "Data warehousingda ma’lumotlarni tozalash va normallashtirish usullarini o‘rganish."),
    (5, "OLAP kublari va ular orqali ko‘p o‘lchamli tahlil qilish."),
    (5, "Data warehousingda vaqt omilining ahamiyati. Data mining tushunchasi va asosiy maqsadlarini tahlil qilish."),
    (5, "Data mining jarayonining asosiy bosqichlari (KDD – Knowledge Discovery in Databases) o‘rganish va amaliy misollar tuzish."),
    (5, "Data miningda assotsiatsiya qoidalari (Apriori algoritmi). Klasterlash algoritmlari: K-means va Hierarchical clusteringlarni modellarini tuzish."),
    (5, "Data miningda klassifikatsiya usullari: Decision Tree va Naive Bayes usullaridan foydalanib dasturlar tuzish."),
    (5, "Neural tarmoqlar va ularning data miningdagi roli.Regression tahlilining data miningda qo‘llash va model ishlab chiqish."),
    (5, "Data miningda qo‘llaniladigan o‘lchovlar: Support, Confidence, Lift. Outlier detection noan’anaviy ma’lumotlarni aniqlash."),
    (5, "Data mining va Business Intelligence o‘rtasidagi bog‘liqlik. Ma’lumotlarni vizualizatsiya qilish."),
    (5, "Big Data va Data mining: muammolar va imkoniyatlar. Data warehouse va cloud computing integratsiyasini amalga oshirish."),
    (5, "Data miningda text mining usullari. Web mining: veb ma’lumotlarni izlash va tahlil qilish."),
    (5, "Data miningda social network analysis (SNA). Data miningda ma’lumotlar maxfiyligi va xavfsizligi muammolari barataraf etish."),
    (4, "Data miningni tibbiyot va sog‘liqni saqlashda qo‘llash va amliy loyihalar ishlab chiqish."),
    (4, "Data warehousing va data miningning zamonaviy dasturiy vositalaridan (Oracle, Microsoft SSAS, IBM InfoSphere, va h.k.) foydalanib dasturiy mahsulotlar ishlab chiqish"),
]
TN = [
    # Kasbiy kompetensiyalar
    "TN1. Ma’lumotlarga intellektual ishlov berishda foydalaniladigan sohalar (statistika, mashinali o‘qitish, malumotlar bazasi), ma’lumotlarning xususiyatlarini o‘rganadi.",
    "TN2. Ma’lumotlar obyektlari va atributlarining turlari. Ma’lumotlarning umumiy statistik tasniflash haqida tasavvurga ega bo‘ladi.",
    "TN3. MIShB da foydalaniladigan dasturiy vositalar va kutubxonalar (Python, pandas, numpy, sklearn, scipy va shu kabi) haqida tasavvurga ega bo‘ladi",
    "TN4. Ma’lumotlarga dastlabki ishlov berish. Ma’lumotlarni tozalash usullarini bilib oladi.",
    # Ko‘nikmalar
    "TN5. Ma’lumotlar butunligini ta’minlash kabi muhim bilimlarga ega bo‘ladi.",
    "TN6. Anomal (Outlier) ma’lumotlarni aniqlash. Anomal ma’lumotlarni aniqlash usullari bilan ishlash ko‘nikmasi oratdi.",
    "TN7. Statistik yondashuvlar. Ko‘p o‘lchovli ma’lumotlarda Anomal ma’lumotlarni aniqlash jarayonlarini o‘rganadi.",
]
ADABIYOT = [
    # Asosiy adabiyotlar
    "1. В.П. Базы данных. Книга 2 распределенные и удаленные базы данных: учебник.// Москва ИД «ФОРУМ» - ИНФРА-М. – 2018. – С 261.",
    "2. Голитсына О.Л. Базе данных: учеб. Пособие // – 4-е изд., перераб. И доп. – М.: ФОРУМ: ИНФРА-М, 2018. – 400 с.",
    "3. В. Е. Туманов. Проектирование хранилищ данных для приложений систем деловой осведомленности (Бусинесс Интеллигенсэ Сйстем). изд. ИНТУИТ. 2016г. – 957 стр.",
    "4. Бринк Хенрик, Ричардс Джозеф, Феверолф Марк, Машинное обучение, СПб.: Питер, 2017. -336 с.(Серия «Библиотека программиста»)",
    # Qo‘shimcha adabiyotlar
    "5. Han J., Pei J., Tong H. Data Mining: Concepts and Techniques: textbook. // Morgan Kaufmann, Elsevier. – 2022. – P. 752.",
    "6. Kimball R., Ross M. The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling: textbook. // John Wiley & Sons. – 2013. – P. 608.",
    "7. Witten I.H., Frank E., Hall M.A., Pal C.J. Data Mining: Practical Machine Learning Tools and Techniques: textbook. // Morgan Kaufmann. – 2016. – P. 654.",
    "8. Han J., Kamber M., Pei J. Data Mining: Concepts and Techniques: textbook. // Morgan Kaufmann, Elsevier. – 2012. – P. 740.",
    # Axborot manbaalari
    "9. https://icenamor.github.io/files/books/Hands-on-Machine-Learning-with-Scikit-2E.pdf",
    "10. https://www.sciencedaily.com/news/computers_math/artificial_intelligence",
    "11. Hyndman, R.J., & Athanasopoulos, G. (2021). Forecasting: Principles and Practice. OTexts.",
    "12. https://www.sciencedaily.com/news/computers_math/artificial_intelligence",
]
MOSLIK = [
    (r"D:\Bahtiyor\Saytlar\_fan_dasturlari\Fan dasturlari\1-kurs kunduzgi\Data warehousing and data mining (2).pdf",
     "Asosiy fayl bilan aynan bir xil (MD5 mos)."),
    (r"D:\Bahtiyor\Saytlar\_fan_dasturlari\Fan dasturlari\2-kurs kunduzgi\Data warehousing and data mining.pdf",
     "Asosiy fayl bilan aynan bir xil (MD5 mos); «(2)» nusxasi ham bir xil."),
    (r"D:\Bahtiyor\Saytlar\_fan_dasturlari\Fan dasturlari\magstr\Data warehousing and data mining.pdf",
     "Asosiy fayl bilan aynan bir xil (MD5 mos); «(2)» nusxasi ham bir xil."),
    (r"D:\Bahtiyor\Saytlar\_fan_dasturlari\Fan dasturlari\magstr\Ma'lumotlar bazasi va data mining (2-kurs, magistratura, kechki va masofaviy).pdf",
     "Boshqa fan: «Ma’lumotlar bazasi va data mining» ishchi o‘quv dasturi, 70230401 – Kompyuter lingvistikasi, 2-kurs magistratura, kechki va masofaviy; 120 soat: 24 M / 24 A / 72 MT (kod skanda xira, taxminan MBDM1314). Asos sifatida ishlatilmadi."),
    (r"D:\Bahtiyor\Saytlar\_fan_dasturlari\Fan dasturlari\magstr\Ma'lumotlar bazasi va data mining (2-kurs, magistratura, kechki va masofaviy) (2).pdf",
     "Yuqoridagi faylning boshqa skani (MD5 farq qiladi, 5 sahifa, mazmuni bir xil ko‘rinadi); batafsil solishtirilmadi."),
]
IZOH = ("Asos: 70610101 – Kompyuter tizimlari va ularning dasturiy ta’minoti (magistratura, «magistrantlarni»), kunduzgi; o‘quv yili 2026-2027, semestr 2, o‘quv rejadagi tartib raqami 70610101-2, haftasiga 6 soat. "
        "Muqovada kurs ko‘rsatilmagan — 2-semestr bo‘lgani uchun «1-kurs (magistratura)» deb yozildi; bir xil fayl 1-kurs kunduzgi, 2-kurs kunduzgi va magstr papkalarida turibdi. "
        "Skan 5 varaq = hujjatning 1–8-sahifalari (2-, 3-, 5-varaqlar 90° burilgan juft sahifalar). "
        "Soatlar yig‘indisi mos: 15×2=30 M, 21×2=42 A, 20×5+2×4=108 MT, jami 180; «Tajriba» ustunida «-», shuning uchun AMALIY_TUR = amaliy. "
        "Ma’ruza kichik mavzularining oxiridagi kvadrat qavsdagi raqamlar — adabiyotlarga havolalar, aynan qoldirildi; M10 da kursiv qism bitta gap. "
        "Adabiyotlar: 1–4 asosiy, 5–8 qo‘shimcha, 9–12 axborot manbalari; 10 va 12 bir xil havola; 1-manbada muallif familiyasi yo‘q (faqat «В.П.»). "
        "Skandagi xatolar aynan qoldirildi: TN1 «malumotlar», TN6 «ko‘nikmasi oratdi», M7 «texnologiyasining qo‘llash», M11 «visual», MT15 «roli.Regression», MT20 «barataraf», MT21 «amliy», 2-adabiyot «Базе данных», 3-adabiyot «Бусинесс Интеллигенсэ Сйстем». "
        "Mustaqil ta’limdagi ba’zi bandlar oxirida nuqta yo‘q (skandagidek). [o‘qilmadi] joylar yo‘q.")
