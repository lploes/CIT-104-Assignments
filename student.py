"""
File: student.py
Resources to manage a student's name and test scores.
"""


class Student(object):
    """Represents a student."""

    def __init__(self, name, number):
        """All scores are initially 0."""
        self.name = name
        self.scores = []
        for count in range(number):
            self.scores.append(0)

    def getName(self):
        """Returns the student's name."""
        return self.name

    def setScore(self, i, score):
        """Resets the ith score, counting from 1."""
        self.scores[i - 1] = score

    def getScore(self, i):
        """Returns the ith score, counting from 1."""
        return self.scores[i - 1]

    def getAverage(self):
        """Returns the average score."""
        return sum(self.scores) / len(self.scores)

    def getHighScore(self):
        """Returns the highest score."""
        return max(self.scores)

    def __eq__(self, other):
        """Tests for equality: True if the two names are the same."""
        return self.name == other.name

    def __lt__(self, other):
        """Tests for less than: True if this name comes before the other."""
        return self.name < other.name

    def __ge__(self, other):
        """Tests for greater than or equal to."""
        return self.name >= other.name

    def __str__(self):
        """Returns the string representation of the student."""
        return "Name: " + self.name + "\nScores: " + \
               " ".join(map(str, self.scores))


def main():
    """A simple test of all the comparison operators."""
    ken = Student("Ken", 3)
    ann = Student("Ann", 3)
    ken2 = Student("Ken", 3)    # A different object with the same name

    print("Ken == Ann:", ken == ann)       # False
    print("Ken == Ken:", ken == ken2)      # True
    print("Ken != Ann:", ken != ann)       # True
    print("Ken != Ken:", ken != ken2)      # False
    print("Ann < Ken:", ann < ken)         # True
    print("Ken < Ann:", ken < ann)         # False
    print("Ken < Ken:", ken < ken2)        # False
    print("Ken > Ann:", ken > ann)         # True
    print("Ann > Ken:", ann > ken)         # False
    print("Ken >= Ann:", ken >= ann)       # True
    print("Ken >= Ken:", ken >= ken2)      # True
    print("Ann >= Ken:", ann >= ken)       # False
    print("Ann <= Ken:", ann <= ken)       # True
    print("Ken <= Ann:", ken <= ann)       # False


if __name__ == "__main__":
    main()