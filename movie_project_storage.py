import json


def get_movies():
    """
    Returns a dictionary of dictionaries that
    contains the movies information in the database.

    The function loads the information from the JSON
    file and returns the data.
    """
    with open("movie_database.json", "r") as database:
        try:
            return json.load(database)
        except json.JSONDecodeError:
            return {}


def save_movies(movies):
    """
    Gets all your movies as an argument and saves them to the JSON file.
    """
    with open("movie_database.json", "w", encoding="utf-8") as database:
        json.dump(movies, database, indent=4, ensure_ascii=False)


def add_movie(title, year, rating):
    """Adds a movie to the movies database."""
    movie_catalog = get_movies()
    movie_catalog[title] = {"rating": rating, "release_year": year }
    save_movies(movie_catalog)


def delete_movie(title):
    """
    Deletes a movie from the movies database.
    Loads the information from the JSON file, deletes the movie,
    and saves it. The function doesn't need to validate the input.
    """
    movie_catalog = get_movies()
    del movie_catalog[title]
    save_movies(movie_catalog)


def update_movie(title, rating):
    """
    Updates a movie from the movies database.
    Loads the information from the JSON file, updates the movie,
    and saves it. The function doesn't need to validate the input.
    """
    movie_catalog = get_movies()
    movie_catalog[title]["rating"] = rating
    save_movies(movie_catalog)


def get_movie_one_data(mode):
    """Returns dictionary with movie titles as keys and extracted field values
    mode = key of movie datas (example: rating and release_year)"""
    movie_catalog = get_movies()
    movie_catalog_data = {}
    for movie in movie_catalog:
        movie_catalog_data[movie] = movie_catalog[movie][mode]
    return movie_catalog_data