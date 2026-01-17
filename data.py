import json


def get_all_films(file_path: str = "films.json", film_id: int | None = None) -> list[dict] | dict:
    """ Отримує словник фільмів з file_path """
    with open(file_path, 'r') as fp:
        films = json.load(fp)
        if film_id != None and film_id < len(films):
            return films[film_id]
        return films


def get_films(
    username: str,
    file_path: str = "films.json",
    film_id: int | None = None
) -> list[dict] | dict:
    """ Отримує словник фільмів з file_path """
    with open(file_path, 'r') as fp:
        films = json.load(fp)
        if username not in films.keys():
            return []
        if film_id != None and film_id < len(films):
            return films[username][film_id]
        return films[username]


def add_film(username: str,
             film: dict,
             file_path: str = "films.json",
             ):
    """ Додає фільм користувача до file_path """
    films = get_all_films(file_path=file_path, film_id=None)
    if films:
        if username not in films.keys():
            films[username] = []
        films[username].append(film)
        with open(file_path, "w") as fp:
            json.dump(
                films,
                fp,
                indent=4,
                ensure_ascii=False,
            )


def delete_film(username: str,
                film_to_delete: dict,
                file_path: str = "films.json",

                ) -> None:
    """ видаляє фільм з file_path за назвою """

    films = get_all_films(file_path=file_path, film_id=None)
    for film in films:
        if film_to_delete["name"] == film["name"]:
            films[username].remove(film)
    with open(file_path, "w") as fp:
        json.dump(
            films,
            fp,
            indent=4,
            ensure_ascii=False,
        )


def edit_film(username: str,
              film_to_edit: dict,
              file_path: str = "films.json",

              ) -> None:
    """ коректує опис фільму в filepath за назвою """

    films = get_all_films(file_path=file_path, film_id=None)
    for i, film in enumerate(films):
        if film_to_edit["name"] == film["name"]:
            films[username][i] = film_to_edit
    with open(file_path, "w") as fp:
        json.dump(
            films,
            fp,
            indent=4,
            ensure_ascii=False,
        )
