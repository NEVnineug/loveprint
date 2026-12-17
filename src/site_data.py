# -*- coding: utf-8 -*-
"""Curated, structured content for the LovePrint site.

Every fact here is taken from the original site loveprint.com.ua/uk/ (pages noted in comments).
Long-form product/category/blog texts are not duplicated here: they are rendered from
src/data/content.json (the crawled original) by build.py.
"""

SITE = {
    "name": "LovePrint",
    "legal": "Друкарня LovePrint",
    "url": "https://loveprint.com.ua/uk/",
    "since": 2010,                     # mission/: «У квітні 2010 року стартувала…», footer © 2010
    "email": "loveprint29@gmail.com",
    "phones": [                        # contacts/
        {"label": "+38 (093) 771-19-46", "tel": "+380937711946", "note": "Viber · Telegram"},
        {"label": "+38 (050) 019-01-28", "tel": "+380500190128", "note": "Viber"},
    ],
    "viber": "viber://chat?number=%2B380937711946",
    "viber_add": "viber://add?number=380937711946",
    "telegram": "https://t.me/+380937711946",
    "hours": "Пн–Пт 09:00–18:00",
    "hours_note": "Сб, Нд — вихідні; у вихідні відповідаємо по можливості",
    "addresses": [                     # contacts/
        {"city": "Київ", "street": "вул. Марганецька, 22",
         "map": "https://www.google.com/maps/search/?api=1&query=%D0%9A%D0%B8%D1%97%D0%B2%2C+%D0%B2%D1%83%D0%BB.+%D0%9C%D0%B0%D1%80%D0%B3%D0%B0%D0%BD%D0%B5%D1%86%D1%8C%D0%BA%D0%B0%2C+22"},
        {"city": "Харків", "street": "пр-т Гагаріна, 20",
         "map": "https://www.google.com/maps/search/?api=1&query=%D0%A5%D0%B0%D1%80%D0%BA%D1%96%D0%B2%2C+%D0%BF%D1%80%D0%BE%D1%81%D0%BF.+%D0%93%D0%B0%D0%B3%D0%B0%D1%80%D1%96%D0%BD%D0%B0%2C+20"},
    ],
}

# ---------------------------------------------------------------------------
# Catalog taxonomy (re-grouped by customer need; original URLs kept)
# key -> category page path; items -> product page paths
# ---------------------------------------------------------------------------
CATEGORIES = [
    {
        "path": "catalog/tag-labels/", "name": "Бірки для одягу", "short": "Бірки",
        "tagline": "Пришивні, жакардові, текстильні, картонні, шкіряні — усе для маркування бренду одягу",
        "cover": "2023/04/IMG_4004.jpg", "icon": "tag",
        "items": [
            "catalog/tag-labels/clothing-tag-labels/",
            "catalog/labels/textile-etiketki/",
            "catalog/tag-labels/jacquard-tag-labels/",
            "catalog/tag-labels/cardboard-tag/",
            "catalog/tag-labels/jointed-clothes/",
            "catalog/tag-labels/size-clothes/",
            "catalog/tag-labels/leather-labels/",
            "catalog/tag-labels/khlopok-birki/",
            "catalog/tag-labels/silicon-birki/",
            "catalog/tag-labels/wooden-labels/",
            "catalog/tag-labels/chevrons/",
        ],
    },
    {
        "path": "catalog/packaging/", "name": "Упаковка", "short": "Упаковка",
        "tagline": "Коробки з картону, мікрогофрокартону та крафту, пакувальний папір, блістери",
        "cover": "2023/05/IMG_8657.jpeg", "icon": "box",
        "items": [
            "catalog/packaging/cardboard-packaging/",
            "catalog/packaging/upakovka-iz-mikrogofrakartona/",
            "catalog/packaging/pack-kraft-paperboard/",
            "catalog/packaging/packaging-paper/",
            "catalog/packaging/blister-pack/",
            "catalog/packaging/paperboard-blister-blanks/",
            "catalog/packaging/plastic-packaging/",
            "catalog/packaging/large-package/",
        ],
    },
    {
        "path": "catalog/polygraphy/packages/", "name": "Пакети з логотипом", "short": "Пакети",
        "tagline": "Картонні, крафтові, кур’єрські та поліетиленові пакети з друком",
        "cover": "2023/05/IMG_8560.jpeg", "icon": "bag",
        "items": [
            "catalog/polygraphy/packages/pakety-iz-kartona-i-melovanoy-bumagi/",
            "catalog/polygraphy/packages/kraft-pakety/",
            "catalog/polygraphy/packages/kuriyerskie-pakety/",
            "catalog/polygraphy/packages/print-polietilenovyh-paketov-dlya-odezhdy/",
        ],
    },
    {
        "path": "catalog/labels/", "name": "Етикетки та наліпки", "short": "Етикетки",
        "tagline": "Самоклеючі етикетки, об’ємні наліпки, картонні етикетки для товарів",
        "cover": "2015/11/nakleyka-loveprint-1.jpg", "icon": "sticker",
        "items": [
            "catalog/labels/stickers/",
            "catalog/labels/bulk-stickers/",
            "catalog/labels/kartonie-birki/",
            "catalog/labels/labels-waterproof-paper/",
        ],
    },
    {
        "path": "catalog/sublimaciya/", "name": "Текстиль і сублімація", "short": "Текстиль",
        "tagline": "Друк на стрічці та гумці, брендовані подушки, футболки, маски",
        "cover": "2020/07/pechat-na-lente-4.jpg", "icon": "ribbon",
        "items": [
            "catalog/print-na-lente/",
            "catalog/branded-elastic-bands/",
            "catalog/branded-pillows/",
            "catalog/polygraphy/t-shirt-printing/",
            "catalog/zaschitnie-maski/",
        ],
    },
    {
        "path": "catalog/polygraphy/", "name": "Рекламна поліграфія", "short": "Поліграфія",
        "tagline": "Листівки, буклети, плакати, хенгери, квитки, дипломи, скретч-карти",
        "cover": "2013/07/buklety-2.jpg", "icon": "sheet",
        "items": [
            "catalog/polygraphy/compositions-for-designers/",
            "catalog/polygraphy/postal/",
            "catalog/polygraphy/spacial-offer/",
            "catalog/polygraphy/booklets/",
            "catalog/polygraphy/posters/",
            "catalog/polygraphy/hengery/",
            "catalog/polygraphy/tickets/",
            "catalog/polygraphy/diplomas/",
            "catalog/polygraphy/scratch-cards/",
            "catalog/polygraphy/scratch-world-card/",
            "catalog/polygraphy/flagi/",
            "catalog/polygraphy/print-lids/",
        ],
    },
    {
        "path": "catalog/calendars/", "name": "Календарі", "short": "Календарі",
        "tagline": "Настільні та квартальні календарі з вашим дизайном",
        "cover": "2015/11/kalendari-4.jpg", "icon": "calendar",
        "items": ["catalog/calendars/desktop/", "catalog/calendars/quarterly/"],
    },
    {
        "path": "catalog/office-polygraphy/", "name": "Офісна поліграфія", "short": "Офіс",
        "tagline": "Візитки, папки, блокноти, конверти, кубарики, ручки з логотипом",
        "cover": "2015/08/bloknot-firmy.jpg", "icon": "card",
        "items": [
            "catalog/office-polygraphy/business-cards/",
            "catalog/office-polygraphy/folder/",
            "catalog/office-polygraphy/notebooks/",
            "catalog/office-polygraphy/envelopes/",
            "catalog/office-polygraphy/kubariki/",
            "catalog/office-polygraphy/self-copy-account/",
            "catalog/office-polygraphy/pens/",
        ],
    },
    {
        "path": "catalog/pos-materials/", "name": "POS-матеріали", "short": "POS",
        "tagline": "Воблери, некхенгери, шелфтокери, штендери та інше для точок продажу",
        "cover": "2013/07/voblery-5.jpg", "icon": "pos",
        "items": [
            "catalog/pos-materials/wobblers/",
            "catalog/pos-materials/neckhanger/",
            "catalog/pos-materials/shelftokery/",
            "catalog/pos-materials/show-card/",
            "catalog/pos-materials/shtender/",
            "catalog/pos-materials/akrilayts/",
            "catalog/pos-materials/djumbi/",
            "catalog/pos-materials/dispenser/",
            "catalog/pos-materials/mobile/",
            "catalog/pos-materials/leflet-holder/",
        ],
    },
    {
        "path": "catalog/outdoor-advertising/", "name": "Зовнішня реклама", "short": "Зовнішня",
        "tagline": "Широкоформатний друк, друк на ПВХ, LED-таблички",
        "cover": "2013/07/shirokoformatnaya-pechat-3.jpg", "icon": "billboard",
        "items": [
            "catalog/outdoor-advertising/large-format-printing/",
            "catalog/outdoor-advertising/printing-pvh/",
            "catalog/outdoor-advertising/led-plate/",
        ],
    },
]

# Card thumbnails (original catalog thumbnails / best product photo)
COVERS = {
    "catalog/tag-labels/clothing-tag-labels/": "2023/04/IMG_4008.jpeg",
    "catalog/labels/textile-etiketki/": "2021/03/photo_2021-03-19_01-47-20.jpg",
    "catalog/tag-labels/jacquard-tag-labels/": "2015/11/jacquard-labels.jpg",
    "catalog/tag-labels/cardboard-tag/": "2023/05/IMG_3913.jpeg",
    "catalog/tag-labels/jointed-clothes/": "2016/05/jointed-clothes-7.jpg",
    "catalog/tag-labels/size-clothes/": "2016/05/image-size-clothes-1.jpg",
    "catalog/tag-labels/leather-labels/": "2016/04/image-leather-tag-6.jpg",
    "catalog/tag-labels/khlopok-birki/": "2021/09/hlopkovaya-birka-5.jpg",
    "catalog/tag-labels/silicon-birki/": "2021/09/silikonovaya-birka-4.jpg",
    "catalog/tag-labels/wooden-labels/": "2018/03/wooden-label-2.jpg",
    "catalog/tag-labels/chevrons/": "2017/03/shevron-3.jpg",
    "catalog/packaging/cardboard-packaging/": "2020/09/korobka-3.jpg",
    "catalog/packaging/upakovka-iz-mikrogofrakartona/": "2020/09/korobka-1.jpg",
    "catalog/packaging/pack-kraft-paperboard/": "2014/12/pack-kraft-karton-1.jpg",
    "catalog/packaging/packaging-paper/": "2014/07/упаковочная-бумага.jpg",
    "catalog/packaging/blister-pack/": "2014/10/blister-1.jpg",
    "catalog/packaging/paperboard-blister-blanks/": "2014/10/LovePrint-okean-86х151-4+1-print1.jpg",
    "catalog/packaging/plastic-packaging/": "2013/08/upakovka-iz-plastika-1.jpg",
    "catalog/packaging/large-package/": "2013/09/paper-bags-1.jpg",
    "catalog/polygraphy/packages/pakety-iz-kartona-i-melovanoy-bumagi/": "2023/05/MG_6091.jpg",
    "catalog/polygraphy/packages/kraft-pakety/": "2021/09/kraft-paket-1.jpg",
    "catalog/polygraphy/packages/kuriyerskie-pakety/": "2021/09/kurierskiy-paket-1.jpg",
    "catalog/polygraphy/packages/print-polietilenovyh-paketov-dlya-odezhdy/": "2020/07/pechat-na-lente-11.jpg",
    "catalog/labels/stickers/": "2015/11/nakleyka-loveprint-1.jpg",
    "catalog/labels/bulk-stickers/": "2014/11/nakleyki-obiemnie-5.jpg",
    "catalog/labels/kartonie-birki/": "2013/07/kartonie-birki-8.jpg",
    "catalog/labels/labels-waterproof-paper/": "2014/10/govyadina_print-01.jpg",
    "catalog/print-na-lente/": "2020/07/pechat-na-lente-4.jpg",
    "catalog/branded-elastic-bands/": "2020/02/rezinki-loveprint-2.jpg",
    "catalog/branded-pillows/": "2020/02/podushki-loveprint-4.jpg",
    "catalog/polygraphy/t-shirt-printing/": "2015/10/futbolka-ukraine.jpg",
    "catalog/zaschitnie-maski/": "2020/07/maski-3.jpg",
    "catalog/polygraphy/compositions-for-designers/": "2016/01/comp-3.jpg",
    "catalog/polygraphy/postal/": "2013/07/otkritki-3.jpg",
    "catalog/polygraphy/spacial-offer/": "2013/07/akciya-na-pechat-31.jpg",
    "catalog/polygraphy/booklets/": "2013/07/buklety-2.jpg",
    "catalog/polygraphy/posters/": "2015/11/plakat-remarketing-loveprint.jpg",
    "catalog/polygraphy/hengery/": "2013/07/henger-4.jpg",
    "catalog/polygraphy/tickets/": "2013/07/bilety-31.jpg",
    "catalog/polygraphy/diplomas/": "2013/07/diplomy-41.jpg",
    "catalog/polygraphy/scratch-cards/": "2013/07/scretch-card-6.jpg",
    "catalog/polygraphy/scratch-world-card/": "2014/10/scratch-world-card.jpg",
    "catalog/polygraphy/flagi/": "2014/07/international-table-flags.jpg",
    "catalog/polygraphy/print-lids/": "2013/09/print-lids-3.jpg",
    "catalog/calendars/desktop/": "2013/07/nastolniy-kalendar.jpg",
    "catalog/calendars/quarterly/": "2015/11/kalendari-4.jpg",
    "catalog/office-polygraphy/business-cards/": "2013/07/vizitki-3.jpg",
    "catalog/office-polygraphy/folder/": "2013/07/papki-5.jpg",
    "catalog/office-polygraphy/notebooks/": "2015/08/bloknot-firmy.jpg",
    "catalog/office-polygraphy/envelopes/": "2013/07/konverty-3.jpg",
    "catalog/office-polygraphy/kubariki/": "2013/07/kubariki-4.jpg",
    "catalog/office-polygraphy/self-copy-account/": "2013/07/samokopirushiesy-cheta-4.jpg",
    "catalog/office-polygraphy/pens/": "2013/07/ruchki-5.jpg",
    "catalog/pos-materials/wobblers/": "2013/07/voblery-5.jpg",
    "catalog/pos-materials/neckhanger/": "2013/07/neckhenger-1.jpg",
    "catalog/pos-materials/shelftokery/": "2013/08/shelf.png",
    "catalog/pos-materials/show-card/": "2013/08/shoukard.jpg",
    "catalog/pos-materials/shtender/": "2013/08/stender.jpg",
    "catalog/pos-materials/akrilayts/": "2013/08/akrillights.jpg",
    "catalog/pos-materials/djumbi/": "2013/08/jumbi.jpg",
    "catalog/pos-materials/dispenser/": "2013/08/dispencer.jpg",
    "catalog/pos-materials/mobile/": "2013/08/mobile.jpg",
    "catalog/pos-materials/leflet-holder/": "2013/08/leflet_holders.jpg",
    "catalog/outdoor-advertising/large-format-printing/": "2013/07/shirokoformatnaya-pechat-3.jpg",
    "catalog/outdoor-advertising/printing-pvh/": "2013/07/pvh-4.jpg",
    "catalog/outdoor-advertising/led-plate/": "2013/07/led-tablichki-3.jpg",
}

# Clean display names (original H1s are sometimes long / SEO-ish)
NAMES = {
    "catalog/tag-labels/cardboard-tag/": "Картонні бірки",
    "catalog/packaging/upakovka-iz-mikrogofrakartona/": "Упаковка з мікрогофрокартону",
    "catalog/packaging/large-package/": "Паперові мішки",
    "catalog/polygraphy/packages/pakety-iz-kartona-i-melovanoy-bumagi/": "Пакети з картону та крейдованого паперу",
    "catalog/polygraphy/packages/print-polietilenovyh-paketov-dlya-odezhdy/": "Поліетиленові пакети для одягу",
    "catalog/labels/labels-waterproof-paper/": "Етикетки на напіввологостійкому папері",
    "catalog/branded-pillows/": "Брендовані подушки",
    "catalog/zaschitnie-maski/": "Захисні маски з логотипом",
    "catalog/polygraphy/compositions-for-designers/": "Комплекти для дизайнерів одягу",
    "catalog/polygraphy/posters/": "Плакати А1, А2, А3",
    "catalog/polygraphy/spacial-offer/": "Листівки та флаєри у збірних тиражах",
    "catalog/tag-labels/chevrons/": "Шеврони",
}

# SEO landing pages of the original site: kept at the same URLs, attached to a category.
LANDINGS = {
    "catalog/polygraphy/packages/": [
        "bumazhnye-pakety-s-logotipom/", "podarochnye-bumazhnye-pakety/", "belye-bumazhnye-pakety/",
        "malenkie-podarochnye-pakety/", "bumazhnye-pakety-iz-kraft-bumagi/", "bumazhnye-upakovochnye-pakety/",
        "bumazhnye-podarochnye-pakety-kupit-optom/", "bumazhnye-pakety-harkov/",
        "bumazhnye-pakety-dnepropetrovsk/", "bumazhnye-pakety-odessa/",
    ],
    "catalog/packaging/": [
        "upakovochnye-kartonnye-korobki/", "upakovka-iz-gofrokartona/", "proizvodstvo-pischevoy-upakovki/",
        "proizvodstvo-tverdoy-kartonnoy-upakovki/", "proizvodstvo-upakovki-dnepropetrovsk/",
        "proizvodstvo-upakovki-odessa/",
    ],
    "catalog/labels/": [
        "camokleyaschiesya-etiketki/", "camokleyaschiesya-etiketki-v-rulonah/",
        "samokleyashiesya-etiketki-dlya-printera/", "izgotovlenie-birok-na-kabel/",
    ],
    "catalog/tag-labels/": ["izgotovlenie-vshivnyh-yarlykov/", "yarlyki-dlya-novogodnih-podarkov/"],
}

# Old URLs that duplicate other pages -> redirect target
REDIRECTS = {
    "catalog/packaging/cardboard-packaging-p2/": "catalog/packaging/cardboard-packaging/",
    "packaging/": "catalog/packaging/",
    "pay/": "delivery/#pay",
    "testimonials/comment-page-2/": "testimonials/",
    "testimonials/comment-page-3/": "testimonials/",
    "testimonials/comment-page-8/": "testimonials/",
    "discounts/": "promo/",
    "webpush-loveprint/": "",
}

# ---------------------------------------------------------------------------
# Home page content
# ---------------------------------------------------------------------------
HERO_FACTS = [  # all from the original site
    {"k": "з 2010", "v": "друкуємо для брендів"},                      # mission/
    {"k": "від 100 шт", "v": "мінімальний тираж текстильних бірок"},    # textile-etiketki/
    {"k": "50%", "v": "передоплати — і замовлення йде в друк"},          # pay/
    {"k": "Україна + світ", "v": "доставка Новою поштою та за кордон"},   # delivery/
]

# «Для кого» — scenarios taken from the original home page text
SCENARIOS = [
    {"title": "Бренд одягу", "text": "Бірки з логотипом, составники, розмірники, шеврони, пакети та коробки — плюс фірмовий стиль з нуля або ребрендинг.",
     "links": [("Бірки на одяг", "catalog/tag-labels/clothing-tag-labels/"), ("Составники", "catalog/tag-labels/jointed-clothes/"), ("Комплекти для дизайнерів", "catalog/polygraphy/compositions-for-designers/")],
     "img": "2023/04/photo_2023-04-18_01-48-00.jpg"},
    {"title": "Косметика", "text": "Надійні самоклеючі етикетки — барвисті чи лаконічні, з тисненням золотом або сріблом.",
     "links": [("Наліпки та етикетки", "catalog/labels/stickers/"), ("Об’ємні наліпки", "catalog/labels/bulk-stickers/")],
     "img": "2014/11/nakleyki-obiemnie-5.jpg"},
    {"title": "Подарунки партнерам", "text": "Упаковка з вашим логотипом і фірмові вітальні листівки для колег та партнерів.",
     "links": [("Упаковка з картону", "catalog/packaging/cardboard-packaging/"), ("Листівки", "catalog/polygraphy/postal/")],
     "img": "2023/05/IMG_8643.jpeg"},
    {"title": "Виставки та конференції", "text": "Пакети, папки, каталоги, листівки, візитки та вся офісна поліграфія до події.",
     "links": [("Папки", "catalog/office-polygraphy/folder/"), ("Буклети, каталоги", "catalog/polygraphy/booklets/"), ("Візитки", "catalog/office-polygraphy/business-cards/")],
     "img": "2015/08/bloknot-firmy.jpg"},
    {"title": "Постільна білизна і текстиль", "text": "Коробки та составники для постільної білизни, нашивки, брендовані сатинові стрічки.",
     "links": [("Друк на стрічці", "catalog/print-na-lente/"), ("Друк на гумці", "catalog/branded-elastic-bands/")],
     "img": "2020/07/pechat-na-lente-7.jpg"},
]

# Reference prices quoted on the original site (UAH). src = page the number comes from.
PRICES = [
    {"name": "Сатинові та нейлонові бірки", "spec": "100 шт, у рулонах, виготовлення 2 дні", "price": "950 грн", "src": "catalog/labels/textile-etiketki/"},
    {"name": "Габардинові бірки", "spec": "100 шт, невеликий розмір", "price": "849 грн", "src": "catalog/labels/textile-etiketki/"},
    {"name": "Картонні бірки 40×100 мм", "spec": "100 шт, крейдований картон 400 г/м², матова ламінація", "price": "989 грн", "src": "catalog/tag-labels/cardboard-tag/"},
    {"name": "Комплект бренду: картонна бірка + составник + вшивна бірка", "spec": "100 комплектів, зі знижкою 10%", "price": "1399 грн", "src": "catalog/polygraphy/compositions-for-designers/"},
    {"name": "Самоклеючі наліпки 30×50 мм", "spec": "1000 шт, повноколір", "price": "699 грн", "src": "catalog/labels/stickers/"},
    {"name": "Паперові пакети 20×16×9 см", "spec": "1000 шт, картон 210 г/м², ламінація, мотузкові ручки", "price": "12,99 грн/шт", "src": "catalog/polygraphy/packages/"},
    {"name": "Коробка «кришка + дно» 38×28×7 см", "spec": "1000 шт, повнокольоровий друк кришки", "price": "16,90 грн/шт", "src": "catalog/packaging/cardboard-packaging/"},
    {"name": "Листівки А6 у збірному тиражі", "spec": "1000 шт, крейда 130 г/м², 4+4, 1–3 дні", "price": "250 грн", "src": "promo/"},
]

PROMOS = [  # home slider of the original site (2019/11/Slide11/22/33-ukr.jpg)
    {"title": "100 пришивних бірок + 100 у подарунок",
     "text": "Акція на бірки невеликого розміру 1,5×6 см, матеріал — атлас або габардин на вибір.",
     "code": "AGpresent", "href": "catalog/labels/textile-etiketki/"},
    {"title": "Картонні + пришивні бірки — кріплення в подарунок",
     "text": "Замовляйте картонні та пришивні бірки разом — кріплення даруємо. Акція на бірки 1,5×6 см.",
     "code": "PKpresent", "href": "catalog/labels/textile-etiketki/"},
    {"title": "Комплекти для дизайнерів одягу зі знижкою до 40%",
     "text": "Бірка картонна, составник, вшивна бірка та пакет — 100, 200 або 500 комплектів зі знижкою 10%, 25% або 40%.",
     "code": "", "href": "catalog/polygraphy/compositions-for-designers/"},
    {"title": "Листівки та флаєри у збірних тиражах — до −70%",
     "text": "Друк на А2 машині у збірних тиражах. Термін виготовлення 1–3 дні.",
     "code": "", "href": "promo/"},
]

STEPS = [  # how ordering works — compiled from delivery/, pay/, contacts/, art-requirements/, textile-etiketki/
    {"t": "Заявка", "d": "Напишіть у Viber/Telegram або залиште заявку на сайті: виріб, розмір, тираж і, якщо є, макет. Заявки з месенджерів обробляємо першочергово."},
    {"t": "Прорахунок і макет", "d": "Менеджер прорахує вартість під ваш тираж. Немає макета — його створить наша дизайн-студія."},
    {"t": "Передоплата 50%", "d": "Цього достатньо, щоб замовлення пішло в друк. Карта ПриватБанку, банківський переказ або безготівковий розрахунок з ПДВ."},
    {"t": "Виробництво", "d": "Друкуємо на власному виробництві. Для текстильних бірок — фото пробного зразка на затвердження перед тиражем."},
    {"t": "Доставка", "d": "Нова пошта на склад або до дверей по всій Україні, а також доставка в країни Європи та Америки."},
]

FAQ = [  # answers only from the original site
    ("Який мінімальний тираж?",
     "Залежить від виробу. Сатинові, нейлонові, атласні та габардинові бірки — від 100 шт; жакардові — від 500 шт; самоклеючі етикетки — від 500 шт. Точний мінімум для вашого виробу підкаже менеджер."),
    ("Скільки часу займає виготовлення?",
     "Наприклад, сатинові бірки в рулонах — 2 дні, бірки з матового текстилю — близько 4 днів, жакардові — близько 2 тижнів, листівки у збірних тиражах — 1–3 дні. Строки для вашого замовлення уточнимо при прорахунку."),
    ("Як оплатити замовлення?",
     "Для запуску в друк достатньо 50% передоплати. Оплата на карту ПриватБанку (такі замовлення обробляються першочергово), банківський переказ або безготівковий розрахунок з ПДВ — надаємо повний пакет документів."),
    ("Ви доставляєте по Україні?",
     "Так, Новою поштою — на склад або до дверей. Також доставляємо в країни Європи та Америки. Вартість доставки менеджер прорахує індивідуально."),
    ("У якому форматі потрібен макет?",
     "PDF, Corel Draw (*.cdr), Adobe Illustrator (*.ai, *.eps), Photoshop (*.tif, *.psd) — у CMYK, 300 dpi, з вильотом під обріз. Для бірок макет потрібен у векторі; створення макета з .jpeg — 249 грн. Детально — на сторінці «Вимоги до макетів»."),
    ("Немає макета чи логотипа — допоможете?",
     "Так. Дизайн-студія LovePrint розробить макет, логотип, фірмовий стиль чи упаковку: візитка — від 200 грн, логотип — від 800 грн, дизайн упаковки — від 800 грн."),
    ("Чи можна приїхати в офіс?",
     "Так, за попереднім записом: у Києві — вул. Марганецька, 22, у Харкові — пр-т Гагаріна, 20. Працюємо пн–пт з 09:00 до 18:00."),
]

DESIGN_PRICES = [  # design-studio/
    ("Візитка", "від 200 грн"), ("Розробка текстового лого (підбір шрифту)", "від 200 грн"),
    ("Розробка розкрою упаковки", "від 300 грн"), ("Єврофлаєр, листівка А6, А5, хенгери", "від 400–500 грн"),
    ("Євробуклет", "від 700 грн"), ("Розробка логотипу", "від 800 грн"),
    ("Логотип з опрацюванням ідеї", "від 800 грн"), ("Розробка дизайну упаковки", "від 800 грн"),
    ("Неймінг", "від 1000 грн"), ("Створення фірмового стилю", "від 1500 грн"),
    ("Фірмовий стиль (розширений)", "від 3000 грн"),
]

TESTIMONIALS = [  # testimonials/ — scanned letters of gratitude
    {"company": "ТОВ «АгроРось»", "img": "price-agro-ros.jpg",
     "text": "Від імені керівництва ТОВ «АгроРось» хочемо висловити Вам особисто і всьому вашому колективу величезну подяку за увагу, розуміння, багаторічну працю, теплу і приємну атмосферу в роботі і, звичайно ж, за оперативну роботу!"},
    {"company": "«Веко Меблі»", "img": "price-beko.jpg",
     "text": "Компанія «Веко Меблі» висловлює величезну подяку друкарні LovePrint за оперативну роботу! Ціна і якість нас приємно здивували 😉"},
    {"company": "Лентер", "img": "price-lenter.jpg",
     "text": "Дякуємо компанії LovePrint за якісну роботу, оперативність і професіоналізм. Замовлення виконали дуже якісно, оперативно, без затримок, друк яскравий і чіткий."},
    {"company": "Дім кофе", "img": "2015/06/otziv-dom-kofe-loveprint.jpg",
     "text": "Дякуємо компанії LovePrint за якісну роботу, оперативність і професіоналізм. Наша компанія залишилася дуже задоволена замовленням, було дуже приємно з вами працювати."},
    {"company": "Agrana Fruit Ukraine", "img": None,
     "text": "ООО «Agrana Fruit Ukraine» висловлює свою подяку як компанії LovePrint, так і її співробітникам за професіоналізм у роботі та оперативність у виконанні замовлень."},
    {"company": "IT-компанія", "img": "price-it.jpg",
     "text": "Висловлюємо колективу слова подяки за плідну співпрацю. Вас відрізняє сумлінне ставлення до справи та високий професіоналізм."},
]

# Gallery titles (original bwg galleries are titled in Russian) -> Ukrainian
GALLERY_TITLES = {
    "birki-atlas": "Атласні бірки", "jacquard-birki": "Жакардові бірки", "birki-satin": "Сатинові бірки",
    "birki-gabardin": "Габардинові бірки", "birki-neylon": "Нейлонові бірки", "birki-leather": "Шкіряні бірки",
    "birki-karton": "Картонні бірки", "shevrons": "Шеврони", "labels": "Етикетки", "stickers-bulk": "Об’ємні наліпки",
    "cardboard-packaging": "Упаковка з картону", "cardboard-packages": "Картонні пакети",
    "packaging-paper": "Пакувальний папір", "plastic-packaging": "Упаковка з пластику",
    "chekhly-dlya-odezhdy": "Чохли для одягу", "calendars": "Календарі", "business-cards": "Візитки",
    "document-case": "Папки", "notepads": "Блокноти", "envelopes": "Конверти", "kubariki": "Кубарики",
    "pens": "Друк на ручках", "self-copying-accounts": "Самокопіювальні рахунки", "booklets": "Буклети",
    "postcards": "Листівки", "printing-flyers": "Флаєри", "posters": "Плакати", "tickets": "Квитки",
    "diploma": "Дипломи і сертифікати", "scratch-cards": "Скретч-карти", "hengers": "Хенгери",
    "wobblers": "Воблери", "neckhangers": "Некхенгери", "large-format-printing": "Широкоформатний друк",
    "printing-pvc": "Друк на ПВХ", "led": "LED-таблички", "travel-accessories": "Туристичні аксесуари",
}
GALLERY_GROUPS = [
    ("Бірки", ["birki-atlas", "jacquard-birki", "birki-satin", "birki-gabardin", "birki-neylon", "birki-leather", "birki-karton", "shevrons"]),
    ("Упаковка і пакети", ["cardboard-packaging", "cardboard-packages", "packaging-paper", "plastic-packaging", "chekhly-dlya-odezhdy"]),
    ("Етикетки", ["labels", "stickers-bulk"]),
    ("Поліграфія", ["calendars", "business-cards", "document-case", "notepads", "envelopes", "kubariki", "pens", "self-copying-accounts", "booklets", "postcards", "printing-flyers", "posters", "tickets", "diploma", "scratch-cards", "travel-accessories"]),
    ("POS і реклама", ["hengers", "wobblers", "neckhangers", "large-format-printing", "printing-pvc", "led"]),
]

# Client names from the original home page logo carousel
CLIENT_COUNT_LOGOS = 32
