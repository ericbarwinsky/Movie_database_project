import statistics as stat
import random as rm
import difflib

import colorama as cr
import matplotlib.pyplot as plt

import movie_project_storage as ms


def print_menu_movie_catalog():
    """ Shows menu on terminal """
    print(cr.Fore.MAGENTA+"\nMenu:")
    print("0. Exit")
    print("1. List movies")
    print("2. Add movie")
    print("3. Delete movie")
    print("4. Update movie")
    print("5. Stats")
    print("6. Random movie")
    print("7. Search movie")
    print("8. Movie sorted by rating")
    print("9. Movie sorted by year")
    print("10. Movie filter")
    print("11. Create rating histogramm")
    print("12. Create year histogramm\n")


def get_user_menu_number():
    """Returns a valid user input from the menu options."""
    while True:
        try:
            user_choice = int(input(cr.Fore.LIGHTBLUE_EX+"Enter choice (0-12)   "))
        except ValueError:
            print(cr.Fore.RED+"Invalid input, choose a number from 0 to 12")
        else:
            if 0 <= user_choice <= 12:
                return user_choice
            else:
                print(cr.Fore.RED + "Invalid input, choose a number from 0 to 12")


def show_movie_catalog(movie_catalog):
    """Displays the date entry from movie_database.json."""
    counter = len(movie_catalog)
    print(f"{counter} movies in total")
    for movie, data in movie_catalog.items():
        rating = data["rating"]
        release_year = data["release_year"]
        print(f"{movie} ({release_year}): {rating}")


def add_movie_catalog(movie_catalog):
    """Adds a valid movie entry to the database."""
    movie_release_year = None
    movie_grade = None

    while True:
        movie_titel = input(cr.Fore.LIGHTBLUE_EX+"Please enter new movie title:   ")
        if len(movie_titel) < 1:
            print(cr.Fore.RED+"Movie name must not be empty.")
            continue
        elif movie_titel in movie_catalog:
            print(cr.Fore.RED+"This title already exists")
            continue
        else:
            break

    while True:
        try:
            movie_release_year = input(cr.Fore.LIGHTBLUE_EX+"Please enter new movie year:   ")
            movie_release_year = movie_release_year.strip()
            if len(movie_release_year) != 4:
                raise ValueError
            movie_release_year = int(movie_release_year)
        except (ValueError, TypeError):
            print(cr.Fore.RED+"Four numbers must be entered for the year.")
            continue
        else:
            break

    while True:
        try:
            movie_grade = float(input(cr.Fore.LIGHTBLUE_EX+"Please enter new movie grade (0-10):   "))
        except (ValueError, TypeError):
            print(cr.Fore.RED+"A number between 0 and 10 must be entered."
                              " (One decimal place is allowed.)")
            continue
        else:
            if not (0 <= movie_grade <= 10):
                print(cr.Fore.RED + "A number between 0 and 10 must be entered."
                                    " (One decimal place is allowed.)")
                continue
            else:
                movie_grade = movie_grade
                break

    ms.add_movie(movie_titel, movie_release_year, movie_grade)
    print(cr.Fore.MAGENTA + f"Movie '{movie_titel}' successfully added. ")


def delete_movie_catalog(movie_catalog):
    """Delete a movie from the database by title."""
    delete_movie = input(cr.Fore.LIGHTBLUE_EX+"Please enter the title to be deleted: ")
    if delete_movie in movie_catalog:
        ms.delete_movie(delete_movie)
        print(cr.Fore.MAGENTA+f"The movie '{delete_movie}' was deleted.")
    else:
        print(cr.Fore.RED+f"The title '{delete_movie}' does not exist!")


def new_rating_movie_catalog(movie_catalog):
    """Update the rating of an existing movie."""
    movie_title = input(cr.Fore.LIGHTBLUE_EX+"Please enter the movie title: ")
    movie_new_rating = None
    if movie_title in movie_catalog:
        while True:
            try:
                movie_new_rating = float(input(cr.Fore.LIGHTBLUE_EX+
                                               "Please enter the new movie grade (0-10): "))
                if 0 > movie_new_rating or 10 < movie_new_rating:
                    raise ValueError
                break
            except (ValueError, TypeError):
                print(cr.Fore.RED+"A number between 0 and 10 must be entered."
                                  " (One decimal place is allowed.)")
                continue
        ms.update_movie(movie_title, movie_new_rating)
        print(cr.Fore.MAGENTA+f"Movie '{movie_title}' was updated.")
    else:
        print(cr.Fore.RED+f"The title '{movie_title}' does not exist!")



def stat_movie_catalog():
    """Display statistics: average, median, best and worst movies."""
    movie_catalog_data = ms.get_movie_one_data("rating")

    if not movie_catalog_data:
        print(cr.Fore.RED + "No movies in database.")
        return

    evaluations = list(movie_catalog_data.values())
    average_movies = stat.mean(evaluations)
    median_movies = stat.median(evaluations)
    print(f"Average rating: {average_movies:.1f}")
    print(f"Median of movies: {median_movies} ")

    max_evaluation = max(evaluations)
    min_evaluation = min(evaluations)
    best_movie = [title for title, evalu in movie_catalog_data.items() if evalu == max_evaluation]
    worst_movie = [title for title, evalu in movie_catalog_data.items() if evalu == min_evaluation]
    print(f"Best movie(s): {', '.join(best_movie)}, {max_evaluation}")
    print(f"Worst movie(s): {', '.join(worst_movie)}, {min_evaluation}")


def random_movie_catalog(movie_catalog):
    """Select and display a random movie from the catalog."""
    if not movie_catalog:
        print(cr.Fore.RED + "No movies in database.")
        return

    random_movie = rm.choice(list(movie_catalog))
    rating = movie_catalog[random_movie]["rating"]
    release_year = movie_catalog[random_movie]["release_year"]
    print(f"Your movie for tonight from the year"
          f" {release_year}: {random_movie}, it's rated {rating}")


def search_movie_catalog(movie_catalog):
    """Search for movies by partial title match using fuzzy matching."""
    user_search = input(cr.Fore.LIGHTBLUE_EX+"Enter part of movie name: ").lower()
    search_list = []
    close_matches = difflib.get_close_matches(user_search,
                                              [title.lower() for title in movie_catalog],
                                              n=len(movie_catalog),cutoff=0.4)

    for match in close_matches:
        for title in movie_catalog:
            if match == title.lower():
                search_list.append(f"{title} ({movie_catalog[title]['release_year']}):"
                                   f" {movie_catalog[title]['rating']}")

    if search_list:
        for searching in search_list:
            print(searching)
    else:
        print(cr.Fore.RED+"No suitable film title found")


def user_choice_sorted_rotation():
    """Ask user if sorted list should start from 'highest' value (Y/N)."""
    while True:
        user_choice = input(cr.Fore.LIGHTBLUE_EX+
                            "Do you want to start from the highest value? (Y)Yes (N)No   ")
        user_choice = user_choice.lower()
        match user_choice:
            case "y":
                return True
            case "n":
                return False
            case _:
                print(cr.Fore.RED+"Invalid input")
                continue


def sorted_movie_catalog_rating():
    """Display movies sorted by rating"""
    movie_catalog_data = ms.get_movie_one_data("rating")
    list_tupel_movie_catalog = list(movie_catalog_data.items())
    rotation_choice = user_choice_sorted_rotation()
    list_tupel_movie_catalog.sort(key=lambda x: x[1], reverse=rotation_choice)
    for title, grade in list_tupel_movie_catalog:
        print(f"{title}: {grade}")


def histo_movie_catalog_rating():
    """Create and display histogram of movie ratings (0-10)."""
    movie_catalog_data = ms.get_movie_one_data("rating")
    movie_catalog_value = list(movie_catalog_data.values())
    plt.figure(figsize=(8, 6))
    plt.hist(movie_catalog_value, bins=range(0,11), edgecolor="black")
    plt.title("Distribution of movie ratings")
    plt.xlabel("Grade (1-10)")
    plt.ylabel("Number of movies")
    plt.xticks(range(1, 11))
    plt.grid(axis="y")
    plt.show()


def sorted_movie_catalog_year():
    """Display movies sorted by release year"""
    movie_catalog_data = ms.get_movie_one_data("release_year")
    list_tupel_movie_catalog = list(movie_catalog_data.items())
    rotation_choice = user_choice_sorted_rotation()
    list_tupel_movie_catalog.sort(key=lambda x: x[1], reverse=rotation_choice)
    for title, grade in list_tupel_movie_catalog:
        print(f"{title}: {grade}")


def histo_movie_catalog_year():
    """Create and display histogram of movie release years."""
    movie_catalog_data = ms.get_movie_one_data("release_year")
    value_movie_catalog = list(movie_catalog_data.values())
    highest_year = max(value_movie_catalog)
    lowest_year = min(value_movie_catalog)

    plt.figure(figsize=(18, 6))
    plt.hist(value_movie_catalog,
             bins=range(lowest_year, highest_year +2),
             edgecolor="black")

    plt.title("Distribution of movie years")
    plt.xlabel("Years 19XX-20XX")
    plt.ylabel("Number of movies")
    years = list(range(lowest_year, highest_year + 1))
    labels = [str(y)[-2:] for y in years]
    plt.xticks(years, labels)
    plt.grid(axis="y")
    plt.show()


def filter_movie_catalog_user(movie_catalog):
    """Filter movies by minimum rating and year range."""
    try:
        filter_rating = float(input(cr.Fore.LIGHTBLUE_EX+"Enter minimum rating (leave blank for no minimum rating):   "))
    except (ValueError, TypeError):
        filter_rating = 0
    try:
        filter_start_year = int(input(cr.Fore.LIGHTBLUE_EX+"Enter start year (leave blank for no start year):   "))
    except (ValueError, TypeError):
        filter_start_year = 0
    try:
        filter_end_year = int(input(cr.Fore.LIGHTBLUE_EX+"Enter end year (leave blank for no end year):   "))
    except (ValueError, TypeError):
        filter_end_year = 3000

    print("\nFiltered Movies:")

    for movie, data in movie_catalog.items():
        if data["rating"] >= filter_rating:
            if filter_start_year <= data["release_year"] <= filter_end_year:
                print(f'{movie} ({data["release_year"]}): {data["rating"]}')


def main():
    """Main program loop: display menu and handle user choices."""
    print("********** My Movies Database **********")
    while True:
        movie_catalog = ms.get_movies()
        print_menu_movie_catalog()
        user_choice = get_user_menu_number()
        match user_choice:
            case 0: print(cr.Fore.MAGENTA+"Bye!"); return
            case 1: show_movie_catalog(movie_catalog)
            case 2: add_movie_catalog(movie_catalog)
            case 3: delete_movie_catalog(movie_catalog)
            case 4: new_rating_movie_catalog(movie_catalog)
            case 5: stat_movie_catalog()
            case 6: random_movie_catalog(movie_catalog)
            case 7: search_movie_catalog(movie_catalog)
            case 8: sorted_movie_catalog_rating()
            case 9: sorted_movie_catalog_year()
            case 10: filter_movie_catalog_user(movie_catalog)
            case 11: histo_movie_catalog_rating()
            case 12: histo_movie_catalog_year()
            case _: print(cr.Fore.RED+"Invalid enter")
        input(cr.Fore.MAGENTA+"\nPress enter to continue")


if __name__ == "__main__":
    main()
