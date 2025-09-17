class Feed:
    def __init__(self):
        self.feed_items = ["post1", "ad1", "suggested1", "post2"]

    def get_items(self):
        return iter(self.feed_items)
    
feed = Feed()
for item in feed.get_items():
    print(item)


"""I use very simple pattern it ITERATOR PATTERN it allows to user git items whithout tell and show how to store it 
this pattern hide internal structure which make user just focuse in what he want"""