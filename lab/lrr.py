# lab 3 learniong resource recomnadation system
class Resources:
    def __init__(self,rid,title,topic,difficulty,rating):
        self.rid=rid
        self.title=title
        self.topic=topic
        self.difficulty-difficulty
        self.rating=rating

    def score(self):
        return self.rating
     
    def match_filters(self,topic=None,difficulty=None,min_rating=None,max_duration=None):
        if topic and self.topic !=topic:
            return False
        if difficulty and self.difficulty != difficulty:
            return False
        if min_rating and self.rating<max_duration:
            return False
        return True
    
    def __repr__(self):
        return f"{self.__class__.__name__}(rid={self.rid},title={self.title ! r},rating={self.rating})"
    


class Video(Resources):
    def __init__(self,rid,title,topic,difficulty,rating,duration_min):
        super().__init__(rid,title,topic,difficulty,rating)
        self.duration_min=duration_min

    def score(self):
        return self.rating-(self.duration_min/200)
    
    def matches_filters(self, topic=None, difficulty=None, min_rating=None, max_duration=None):
        if max_duration is not None and self.duration_min>max_duration:
            return False
        return super().matches_filters(topic,difficulty,min_rating)
class Article(Resources):
    def __init__(self, rid, title, topic, difficulty, rating,word_count):
        super().__init__(rid, title, topic, difficulty, rating)
        self.word_count=word_count
    
    def score(self):
        return self.rating-self(self.word_count/1000)

class Book(Resources)
    