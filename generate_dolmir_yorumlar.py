#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import argparse
import random
from typing import List


def build_comments(count: int) -> List[str]:
    random_generator = random.Random()

    tones = [
        "Bence",
        "Şahsen",
        "Dürüst olmak gerekirse",
        "İtiraf edeyim",
        "Kabul edelim",
        "Kısaca söyleyeyim",
        "Objektif bakınca",
        "Samimi olarak",
        "Net konuşayım",
        "Tam olarak",
        "İlk izlenimim",
        "Uzun kullanım sonrası",
        "Rank maçında denedim",
        "Atölyede test ettim",
        "Fragmanı izledim",
        "Yakından bakınca",
    ]

    weapons = [
        "Vandal",
        "Phantom",
        "Operator",
        "Sheriff",
        "Ghost",
        "Classic",
        "Bulldog",
        "Guardian",
        "Spectre",
        "Stinger",
        "Judge",
        "Bucky",
        "Marshal",
        "Ares",
        "Odin",
        "Shorty",
        "Frenzy",
        "Melee",
    ]

    variants = [
        "kırmızı",
        "mavi",
        "mor",
        "yeşil",
        "altın",
        "siyah",
        "beyaz",
        "bakır",
        "zümrüt",
        "yakut",
    ]

    aspect_phrases = [
        "VFX'leri sahneyi dolduruyor",
        "SFX'leri tok ve temiz",
        "bitiricisi tüyleri diken diken ediyor",
        "inspeksiyon animasyonu aşırı tatmin edici",
        "renk varyantları çok dengeli",
        "tema tutarlılığı kusursuz",
        "rünün parıltıları detaya boğmuş",
        "şarjör animasyonu adeta sanat eseri",
        "kill banner farklı ve net",
        "mermi izi ince ve zarif",
        "yakın dövüş izi çok asil",
        "elde tutuş hissi iyi aktarılmış",
        "sekme hissi beklediğim gibi",
        "fiyatı tartışmalı ama değer",
        "Radianite yükseltmeleri mantıklı",
        "lore tarafı beni yakaladı",
        "ışık saçması kararında kalmış",
        "bitirici atmosferi sinematik",
        "kamera sarsıntısı rahatsız etmiyor",
        "model kaplaması yüksek kalite",
    ]

    short_aspects = [
        "VFX çok iyi",
        "SFX tok",
        "bitirici efsane",
        "inspeksiyon güzel",
        "varyantlar başarılı",
        "tema oturmuş",
        "runik parıltı hoş",
        "şarjör animasyonu akıcı",
        "banner farklı",
        "mermi izi zarif",
        "melee izi asil",
        "tutuş hissi iyi",
        "sekme normal",
        "fiyatına değer",
        "yükseltme mantıklı",
        "lore etkileyici",
        "ışık dengeli",
        "atmosfer sinematik",
        "kamera sarsmıyor",
        "kaplama kaliteli",
    ]

    verdicts = [
        "çok iyi",
        "yerinde",
        "tam kararında",
        "abartı değil",
        "bir tık pahalı",
        "tam benlik",
        "herkese göre değil",
        "ikna edici",
        "tartışılır",
        "değer",
    ]

    action_sentences = [
        "Çıkınca direkt alırım.",
        "İndirimi bekler, sonra yükseltirim.",
        "Fiyatına rağmen kaçırmam.",
        "Yükseltme seviyelerini fullemeye değer.",
        "Bütçesi olan hiç düşünmesin.",
        "Ben geçerim, tarzım değil.",
        "Turnuva için birebir.",
        "Rank grind'ında motivasyon olur.",
        "Sesleri aim’i rahatsız etmiyor.",
        "Koleksiyona çok yakışır.",
    ]

    hook_phrases = [
        "gözümü aldı",
        "kulaklarımı şenlendirdi",
        "tema bütünlüğüyle öne çıkıyor",
        "nişangahı kapatmıyor",
        "oyun hissini bozmadı",
        "runik havasıyla akıyor",
        "efektleri sakin ama tok",
        "bitiricisi dillere destan",
        "renk geçişleri akıcı",
        "şık ve karakterli",
    ]

    variant_templates = [
        "Özellikle {v} varyantı kalbimi kazandı.",
        "Ben {v} rengini tercih ederim.",
        "{v_cap} rengi tema ile çok uyumlu.",
        "{v} varyantı sahnede parlıyor.",
        "{v_cap} tonları bu sete yakışmış.",
        "{v} rengi sade ve şık.",
        "{v} varyantı göz alıcı.",
        "{v_cap} dokunuşu premium hissettiriyor.",
        "{v} seçeneği tam benlik.",
        "{v} tonları gözü yormuyor.",
    ]

    emojis = ["🔥", "✨", "⚡", "🎯", "🗡️", "💥", "🧿", "💜", "🧊", "🐺"]

    def make_variant_note(variant: str, index: int) -> str:
        tmpl = variant_templates[index % len(variant_templates)]
        return tmpl.format(v=variant, v_cap=variant.capitalize())

    def choose(items: List[str], index: int) -> str:
        return items[index % len(items)]

    def template_1(tone: str, weapon: str, variant: str, idx: int) -> str:
        aspect = choose(aspect_phrases, idx)
        variant_note = make_variant_note(variant, idx)
        action = choose(action_sentences, idx + 3)
        maybe_emoji = " " + choose(emojis, idx + 7) if (idx % 3 == 0) else ""
        return f"{tone}, Dolmir'in İntikamı {weapon} {aspect}. {variant_note} {action}{maybe_emoji}"

    def template_2(tone: str, weapon: str, variant: str, idx: int) -> str:
        a1 = choose(aspect_phrases, idx)
        a2 = choose(aspect_phrases, idx + 5)
        verdict = choose(verdicts, idx + 2)
        variant_note = make_variant_note(variant, idx + 1)
        return (
            f"Dolmir'in İntikamı seti {weapon} özelinde {a1}, {a2}; "
            f"{tone.lower()} {verdict}. {variant_note} {choose(action_sentences, idx + 4)}"
        )

    def template_3(tone: str, weapon: str, variant: str, idx: int) -> str:
        a = choose(short_aspects, idx)
        verdict = choose(verdicts, idx + 6)
        action = choose(action_sentences, idx + 1)
        variant_note = make_variant_note(variant, idx + 9)
        return (
            f"{weapon} için Dolmir'in İntikamı, {a}; {tone.lower()} {verdict}. "
            f"{action} {variant_note}"
        )

    def template_4(tone: str, weapon: str, variant: str, idx: int) -> str:
        a = choose(aspect_phrases, idx + 8).capitalize()
        action = choose(action_sentences, idx + 2)
        variant_note = make_variant_note(variant, idx + 3)
        maybe_emoji = " " + choose(emojis, idx + 1) if (idx % 4 == 1) else ""
        return (
            f"{tone} şunu söyleyeyim: {a} {weapon} üzerinde ayrı bir seviye. "
            f"{variant_note} {action}{maybe_emoji}"
        )

    def template_5(tone: str, weapon: str, variant: str, idx: int) -> str:
        a = choose(short_aspects, idx + 11)
        verdict = choose(verdicts, idx + 4)
        variant_note = make_variant_note(variant, idx)
        return (
            f"Bu paket tam bir tema işi; {weapon} tarafında {a}. {tone.lower()} {verdict}. "
            f"{variant_note} {choose(action_sentences, idx + 7)}"
        )

    def template_6(tone: str, weapon: str, variant: str, idx: int) -> str:
        a = choose(short_aspects, idx + 13)
        variant_note = make_variant_note(variant, idx + 2)
        action = choose(action_sentences, idx + 5)
        return (
            f"Bitiricisiyle olay olan Dolmir'in İntikamı, {weapon} kullanıcılarını sevindirir: {a}. "
            f"{variant_note} {action}"
        )

    def template_7(tone: str, weapon: str, variant: str, idx: int) -> str:
        verdict = choose(verdicts, idx + 1)
        a = choose(short_aspects, idx + 3)
        variant_note = make_variant_note(variant, idx + 6)
        return (
            f"Fiyat/performans açısından {verdict}. {tone} {weapon} için {a}. {variant_note} "
            f"{choose(action_sentences, idx + 9)}"
        )

    def template_8(tone: str, weapon: str, variant: str, idx: int) -> str:
        hook = choose(hook_phrases, idx)
        action = choose(action_sentences, idx)
        maybe_emoji = " " + choose(emojis, idx + 2) if (idx % 2 == 0) else ""
        return (
            f"{tone}: Dolmir'in İntikamı ({weapon} - {variant}) {hook}. {action}{maybe_emoji}"
        )

    template_funcs = [
        template_1,
        template_2,
        template_3,
        template_4,
        template_5,
        template_6,
        template_7,
        template_8,
    ]

    comments: List[str] = []
    seen = set()

    # Systematic enumeration to guarantee uniqueness and coverage
    total_needed = count
    broken = False
    for t_idx, tmpl in enumerate(template_funcs):
        for tone_idx, tone in enumerate(tones):
            for w_idx, weapon in enumerate(weapons):
                for v_idx, variant in enumerate(variants):
                    # Deterministic index to vary picks across lists
                    idx = (t_idx * 97 + tone_idx * 29 + w_idx * 13 + v_idx * 7)
                    text = tmpl(tone, weapon, variant, idx)
                    if text not in seen:
                        seen.add(text)
                        comments.append(text)
                        if len(comments) >= total_needed:
                            broken = True
                            break
                if broken:
                    break
            if broken:
                break
        if broken:
            break

    # If not enough (unlikely), fill with randomized picks until reaching count
    while len(comments) < total_needed:
        t_idx = random_generator.randrange(len(template_funcs))
        tone = random_generator.choice(tones)
        weapon = random_generator.choice(weapons)
        variant = random_generator.choice(variants)
        idx = random_generator.randrange(10000)
        text = template_funcs[t_idx](tone, weapon, variant, idx)
        if text not in seen:
            seen.add(text)
            comments.append(text)

    # Shuffle for variety
    random_generator.shuffle(comments)
    return comments


def main() -> None:
    parser = argparse.ArgumentParser(description="Dolmir'in İntikamı için Türkçe yorum üretici")
    parser.add_argument("--count", type=int, default=10000, help="Üretilecek yorum sayısı")
    parser.add_argument(
        "--output",
        type=str,
        default="dolmirin-intikami-yorumlar.txt",
        help="Çıktı dosya yolu",
    )
    args = parser.parse_args()

    comments = build_comments(args.count)
    with open(args.output, "w", encoding="utf-8") as f:
        for c in comments:
            f.write(c.strip() + "\n")

    print(f"{len(comments)} yorum yazıldı: {args.output}")


if __name__ == "__main__":
    main()
