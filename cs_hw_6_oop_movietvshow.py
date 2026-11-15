class Media:
    def __init__(self, title, year, director):
        self.title = title
        self.year = year
        self.director = director
        self.rating = None
        self.review = ""

    def add_watched_media(self, rating, review):
        self.rating = rating
        self.review = review

    def display_info(self):
        print(self.title, "(", self.year, ")")
        print("Director:", self.director)
        print("Rating:", self.rating, "/10")
        print("Review:", self.review)


class Movie(Media):
    def __init__(self, title, year, director, duration):
        super().__init__(title, year, director)
        self.duration = duration


class TVShow(Media):
    def __init__(self, title, year, director):
        super().__init__(title, year, director)
        self.watched_episodes = []

    def add_watched_episode(self, episode):
        self.watched_episodes.append(episode)

    def display_info(self):
        super().display_info()
        print("Watched episodes:", self.watched_episodes)

movie1 = Movie("The Godfather", 1972, "Francis Ford Coppola", 175)
show1 = TVShow("Stranger Things", 2016, "The Duffer Brothers")

movie1.add_watched_media(9, "very good")
show1.add_watched_episode("Episode 1: The Vanishing of Will Byers")
show1.add_watched_media(8, "interesting")

movie1.display_info()
show1.display_info()
