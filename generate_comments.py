#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import random

# Comment templates and variations
positive_templates = [
    "Bu set gerçekten çok etkileyici! {aspect} çok güzel işlenmiş.",
    "Fiyatı biraz yüksek ama {aspect} için değer mi diye düşünüyorum.",
    "{weapon} skin'i çok güzel görünüyor, özellikle {feature}.",
    "Bu setin {aspect} çok ilginç, {character} hakkında daha fazla bilgi istiyorum.",
    "{weapon} skin'i diğer setlerden çok farklı, çok beğendim.",
    "{weapon} skin'inin {feature} çok güzel, gerçekten intikam hissi veriyor.",
    "Bu seti almak için para biriktirmem gerekecek ama değer.",
    "{feature} çok epik, gerçekten Dolmir'in öfkesini hissediyorum.",
    "Setin {aspect} çok güzel, {color} tonlar çok şık duruyor.",
    "Bu setin {feature} çok detaylı, Riot gerçekten uğraşmış.",
    "Bu seti alırsam rank atlarım kesin, çok güzel görünüyor.",
    "Bu setin {feature} çok epik, gerçekten intikam alıyor gibi hissediyorum.",
    "Fiyatı çok yüksek ama kalitesi de çok yüksek, değer mi diye düşünüyorum.",
    "{weapon}'ın {feature} çok smooth, çok beğendim.",
    "Bu setin hikayesi çok trajik, {character} çok üzücü.",
    "{weapon}'ın {feature} çok güzel, çok net görünüyor.",
    "Bu setin {feature} çok detaylı, her detayı görebiliyorum.",
    "Bu setin {aspect} çok güzel, {theme} teması çok iyi işlenmiş.",
    "{weapon} skin'inin {feature} çok güzel, gerçekten {emotion} hissediyorum.",
    "Bu setin {feature} çok güzel, {aspect} çok etkileyici.",
]

negative_templates = [
    "Fiyatı çok yüksek, bu kadar para vermek mantıklı mı emin değilim.",
    "Bu setin {aspect} çok kötü, {issue} var.",
    "{weapon} skin'i çok sıradan, {comparison} daha güzel.",
    "Bu setin {feature} çok kötü, {issue} var.",
    "Fiyatı çok yüksek ama kalitesi düşük, değmez.",
    "Bu setin {aspect} çok kötü, {issue} var.",
    "{weapon} skin'inin {feature} çok kötü, {issue} var.",
    "Bu setin {feature} çok kötü, {issue} var.",
    "Bu setin {aspect} çok kötü, {issue} var.",
    "Bu setin {feature} çok kötü, {issue} var.",
]

neutral_templates = [
    "Bu setin {aspect} hakkında ne düşünüyorsunuz?",
    "{weapon} skin'i nasıl görünüyor?",
    "Bu setin {feature} nasıl?",
    "Bu setin {aspect} hakkında bilginiz var mı?",
    "{weapon} skin'inin {feature} nasıl?",
    "Bu setin {feature} nasıl?",
    "Bu setin {aspect} hakkında ne düşünüyorsunuz?",
    "{weapon} skin'i nasıl görünüyor?",
    "Bu setin {feature} nasıl?",
    "Bu setin {aspect} hakkında bilginiz var mı?",
]

creative_templates = [
    "Dolmir'in intikam hikayesi çok etkileyici, {weapon} ile {action} yaparken gerçekten {emotion} hissediyorum.",
    "Bu setin {aspect} çok güzel, {character} karakterinin {trait} özelliğini çok iyi yansıtıyor.",
    "{weapon} skin'inin {feature} çok güzel, {theme} teması çok iyi işlenmiş.",
    "Bu setin {feature} çok güzel, {character} karakterinin {trait} özelliğini çok iyi yansıtıyor.",
    "Dolmir'in intikam hikayesi çok etkileyici, {weapon} ile {action} yaparken gerçekten {emotion} hissediyorum.",
    "Bu setin {aspect} çok güzel, {character} karakterinin {trait} özelliğini çok iyi yansıtıyor.",
    "{weapon} skin'inin {feature} çok güzel, {theme} teması çok iyi işlenmiş.",
    "Bu setin {feature} çok güzel, {character} karakterinin {trait} özelliğini çok iyi yansıtıyor.",
    "Dolmir'in intikam hikayesi çok etkileyici, {weapon} ile {action} yaparken gerçekten {emotion} hissediyorum.",
    "Bu setin {aspect} çok güzel, {character} karakterinin {trait} özelliğini çok iyi yansıtıyor.",
]

# Word lists for variations
weapons = ["Vandal", "Phantom", "Operator", "Sheriff", "Ghost", "Spectre", "Stinger", "Frenzy", "Classic", "Odin", "Ares", "Judge", "Bucky", "Marshall", "Guardian"]
features = ["kill effect", "reload animasyonu", "scope efekti", "inspect animasyonu", "finisher", "ses efektleri", "kill sound", "reload sound", "scope sound", "inspect sound", "finisher sound", "kill effect sound", "reload effect", "scope effect", "inspect effect"]
aspects = ["hikayesi", "tasarımı", "renk paleti", "animasyonları", "ses efektleri", "kill effect", "reload animasyonu", "scope efekti", "inspect animasyonu", "finisher", "tema", "karakter", "geçmiş", "intikam", "öfke"]
characters = ["Dolmir", "Dolmir karakteri", "Dolmir'in geçmişi", "Dolmir'in hikayesi", "Dolmir'in intikamı", "Dolmir'in öfkesi", "Dolmir'in trajedisi", "Dolmir'in geçmişi", "Dolmir'in hikayesi", "Dolmir'in intikamı"]
colors = ["koyu", "açık", "kırmızı", "mavi", "yeşil", "sarı", "mor", "turuncu", "pembe", "beyaz", "siyah", "gri", "altın", "gümüş", "bronz"]
themes = ["intikam", "öfke", "trajedi", "geçmiş", "hikaye", "karakter", "tema", "motif", "stil", "tasarım", "estetik", "görsel", "ses", "animasyon", "efekt"]
emotions = ["öfke", "intikam", "trajedi", "üzüntü", "acı", "nefret", "kin", "düşmanlık", "kızgınlık", "sinir", "hiddet", "öfke", "intikam", "trajedi", "üzüntü"]
actions = ["öldürmek", "vurmak", "atış yapmak", "saldırmak", "savaşmak", "dövüşmek", "çatışmak", "mücadele etmek", "savaşmak", "dövüşmek", "çatışmak", "mücadele etmek", "savaşmak", "dövüşmek", "çatışmak"]
traits = ["öfkesi", "intikamı", "trajedisi", "geçmişi", "hikayesi", "karakteri", "kişiliği", "özelliği", "niteliği", "vasfı", "sıfatı", "özelliği", "niteliği", "vasfı", "sıfatı"]
issues = ["ses problemi", "animasyon hatası", "görsel hata", "performans sorunu", "fiyat sorunu", "kalite sorunu", "tasarım hatası", "renk sorunu", "efekt sorunu", "ses sorunu", "animasyon sorunu", "görsel sorun", "performans sorunu", "fiyat sorunu", "kalite sorunu"]
comparisons = ["diğer setler", "önceki setler", "başka setler", "alternatif setler", "benzer setler", "karşılaştırılabilir setler", "diğer koleksiyonlar", "önceki koleksiyonlar", "başka koleksiyonlar", "alternatif koleksiyonlar", "benzer koleksiyonlar", "karşılaştırılabilir koleksiyonlar", "diğer skinler", "önceki skinler", "başka skinler"]

def generate_comment():
    template_type = random.choice(["positive", "negative", "neutral", "creative"])
    
    if template_type == "positive":
        template = random.choice(positive_templates)
    elif template_type == "negative":
        template = random.choice(negative_templates)
    elif template_type == "neutral":
        template = random.choice(neutral_templates)
    else:
        template = random.choice(creative_templates)
    
    # Replace placeholders
    comment = template.format(
        weapon=random.choice(weapons),
        feature=random.choice(features),
        aspect=random.choice(aspects),
        character=random.choice(characters),
        color=random.choice(colors),
        theme=random.choice(themes),
        emotion=random.choice(emotions),
        action=random.choice(actions),
        trait=random.choice(traits),
        issue=random.choice(issues),
        comparison=random.choice(comparisons)
    )
    
    return comment

# Generate 10,000 unique comments
comments = set()
while len(comments) < 10000:
    comment = generate_comment()
    comments.add(comment)

# Write to file
with open("dolmir_revenge_comments.txt", "w", encoding="utf-8") as f:
    f.write("Valorant Dolmir'in İntikamı Seti Hakkında 10,000 Yorum\n\n")
    for i, comment in enumerate(sorted(comments), 1):
        f.write(f"{i}. {comment}\n")

print(f"Generated {len(comments)} unique comments")