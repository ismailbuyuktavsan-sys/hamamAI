
import json
import random
from datetime import datetime
from pathlib import Path

# HAMAM BOCEGI AI STUDIO
# İlk sürüm: Otomatik Shorts senaryo üreticisi

OUTPUT_DIR = Path("output")
OUTPUT_DIR.mkdir(exist_ok=True)

CHARACTER = {
    "name": "Memo",
    "description": (
        "Komik, kendine güvenen, biraz tembel "
        "ve sürekli başını belaya sokan bir hamam böceği."
    )
}

STORIES = [
    {
        "title": "Memo'nun Gece Vardiyası",
        "idea": "Memo gece mutfağı kendi restoranı ilan eder.",
        "scenes": [
            "Memo mutfağa girer ve kendisini restoran müdürü ilan eder.",
            "Bir ekmek kırıntısını müşterilere sunulacak özel yemek olarak tanıtır.",
            "Hayali müşterilere büyük bir ziyafet verdiğini anlatır.",
            "Sonunda kendi hazırladığı menüyü kendisi bile beğenmez."
        ]
    },
    {
        "title": "Memo İş Görüşmesinde",
        "idea": "Memo bir şirkette işe girmeye çalışır.",
        "scenes": [
            "Memo takım elbisesiyle iş görüşmesine gelir.",
            "İnsan kaynakları ona deneyimini sorar.",
            "Memo bütün evlerde çalıştığını söyler.",
            "Görüşmeci şirketin böcek ilacı ürettiğini açıklayınca Memo donar."
        ]
    },
    {
        "title": "Memo Markette",
        "idea": "Memo alışverişe çıkar ama bütçesini yönetemez.",
        "scenes": [
            "Memo markete girer ve alışveriş listesine bakar.",
            "Bir peynir kırıntısı görünce bütün bütçesini harcamaya karar verir.",
            "Kasada parasının yetmediğini fark eder.",
            "Sonunda alışveriş arabasını bırakıp kaçar."
        ]
    },
    {
        "title": "Memo Ev Sahibi Oluyor",
        "idea": "Memo mutfaktaki küçük bir köşeyi kiraya vermeye çalışır.",
        "scenes": [
            "Memo boş bir dolap köşesini daire ilan eder.",
            "Kendisine lüks rezidans dediği yeri tanıtır.",
            "Kiracı adayı evin çok küçük olduğunu söyler.",
            "Memo aidatın da ayrıca alınacağını açıklar."
        ]
    }
]

def create_episode():
    story = random.choice(STORIES)
    date = datetime.now().strftime("%Y%m%d_%H%M%S")

    episode = {
        "character": CHARACTER,
        "title": story["title"],
        "idea": story["idea"],
        "format": "YouTube Shorts",
        "target_duration": "30-60 seconds",
        "scenes": story["scenes"],
        "status": "SCRIPT_READY",
        "created_at": datetime.now().isoformat()
    }

    json_path = OUTPUT_DIR / f"episode_{date}.json"
    text_path = OUTPUT_DIR / f"episode_{date}.txt"

    json_path.write_text(
        json.dumps(episode, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )

    narration = [
        story["title"],
        "",
        "VIDEO SENARYOSU",
        "",
        *[
            f"Sahne {i}: {scene}"
            for i, scene in enumerate(story["scenes"], start=1)
        ],
        "",
        "Durum: Senaryo hazır, video üretimi bekleniyor."
    ]

    text_path.write_text(
        "\n".join(narration),
        encoding="utf-8"
    )

    print("Yeni bölüm oluşturuldu!")
    print("Başlık:", story["title"])
    print("Dosya:", json_path)

if __name__ == "__main__":
    create_episode()
