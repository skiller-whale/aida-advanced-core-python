"""
The code below creates an iterator that iterates over three words, which are then printed out.

* Run this script and confirm that you see the three words printed out.

* Replace the contents of the message_words function with three yield statements, so it
  outputs the same three words.
"""

class Message:
    def __init__(self):
        self.contents = ["Hello", "There", "Whale"]
        self.index = 0

    def __iter__(self):
        self.index = 0
        return self

    def __next__(self):
        if self.index >= len(self.contents):
            raise StopIteration

        next_content = self.contents[self.index]
        self.index += 1
        return next_content

def message_words():
    # TODO replace the return statement in this function with three yield
    # statements, so that it can be used as a generator function with the
    # same output as Message.
    return []

print()
message = Message()
print("Display the message using the Message class")
for x in message:
    print(x)

print()
print("-------------------------------------------")
print()

print("Display the message using the generator function words")
for x in message_words():
    print(x)

print()
