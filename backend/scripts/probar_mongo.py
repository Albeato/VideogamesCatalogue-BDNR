from uuid import uuid4

from app.adapters.mongo.connection import get_db, ping


def main() -> None:
    ping()
    print("Conexión OK")

    juegos = get_db()["games"]
    juegos.create_index("slug", unique=True)

    juego = {
        "slug": "hades",
        "title": "Hades",
        "genres": ["roguelike", "acción"],
        "platforms": ["PC", "Switch", "PS5"],
        "developer": "Supergiant Games",
        "release_year": 2020,
    }

    # Upsert: si el slug existe lo actualiza; si no, lo crea con un id nuevo
    juegos.update_one(
        {"slug": juego["slug"]},
        {"$set": juego, "$setOnInsert": {"_id": str(uuid4())}},
        upsert=True,
    )

    print("Guardado:", juegos.find_one({"slug": "hades"}))
    print("Total de juegos:", juegos.count_documents({}))


if __name__ == "__main__":
    main()