import oracledb
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

conn = oracledb.connect(
    user=os.getenv("ORACLE_USER"),
    password=os.getenv("ORACLE_PASSWORD"),
    dsn=os.getenv("ORACLE_DSN")
)
cursor = conn.cursor()

# Full list of 36 books: (title, summary)
books = [
    ("1984", "A dystopian novel where the government monitors and controls every aspect of life."),
    ("The Hobbit", "Bilbo Baggins joins a quest to recover a treasure guarded by a dragon."),
    ("To Kill a Mockingbird", "A young girl observes racial injustice as her father defends a Black man."),
    ("Pride and Prejudice", "Elizabeth Bennet navigates love, pride, and societal expectations."),
    ("Fahrenheit 451", "In a future where books are banned, one man questions the system."),
    ("Jane Eyre", "An orphaned girl grows into a strong woman facing hardship and love."),
    ("The Great Gatsby", "Jay Gatsby pursues a dream of love and wealth in the Roaring Twenties."),
    ("Animal Farm", "Farm animals rebel against humans but face new tyranny."),
    ("Brave New World", "People are engineered for roles in a controlled, conditioned society."),
    ("Wuthering Heights", "A haunting story of love and revenge on the Yorkshire moors."),
    ("Moby-Dick", "Captain Ahab obsessively hunts the white whale that maimed him."),
    ("Frankenstein", "A scientist creates life but is horrified by the consequences."),
    ("Dracula", "A solicitor visits Count Dracula's castle and discovers a dark secret."),
    ("The Catcher in the Rye", "Holden Caulfield wanders New York, disillusioned and grieving."),
    ("The Picture of Dorian Gray", "A man stays young while his portrait shows his moral decay."),
    ("The Lord of the Rings", "Frodo Baggins must destroy a powerful ring to stop evil."),
    ("The Alchemist", "A shepherd follows his dream across the desert in search of treasure."),
    ("Of Mice and Men", "Two friends pursue a dream during the Great Depression."),
    ("The Old Man and the Sea", "An aging fisherman battles a giant marlin at sea."),
    ("The Lion, the Witch and the Wardrobe", "Children enter a magical world and fight against evil."),
    ("The Stranger", "An emotionally detached man commits a crime and faces trial."),
    ("A Tale of Two Cities", "Love and sacrifice unfold during the French Revolution."),
    ("Crime and Punishment", "A student wrestles with guilt after committing murder."),
    ("Les Misérables", "An ex-convict seeks redemption while being pursued by the law."),
    ("A Clockwork Orange", "A violent youth is subjected to experimental reformation."),
    ("Slaughterhouse-Five", "A soldier becomes 'unstuck in time' after the bombing of Dresden."),
    ("The Kite Runner", "A man returns to his homeland seeking redemption for past betrayal."),
    ("Life of Pi", "A boy stranded on a boat with a tiger explores survival and faith."),
    ("The Book Thief", "A girl steals books and finds hope during Nazi Germany."),
    ("Beloved", "A former slave is haunted by the ghost of her dead child."),
    ("The Handmaid’s Tale", "In a theocracy, women are reduced to reproductive roles."),
    ("The Road", "A father and son journey through a post-apocalyptic world."),
    ("The Bell Jar", "A young woman struggles with mental illness and identity."),
    ("Emma", "A young woman plays matchmaker in her social circle."),
    ("The Color Purple", "A woman finds her voice despite abuse and oppression."),
    ("The Call of the Wild", "A dog is thrust into the wilderness and embraces his primal instincts.")
]

# Delete existing rows
cursor.execute("DELETE FROM book_summaries")

# Insert all books
for title, summary in books:
    cursor.execute(
        "INSERT INTO book_summaries (title, summary) VALUES (:1, :2)",
        (title, summary)
    )

conn.commit()
cursor.close()
conn.close()
print(" 36 book summaries inserted into Oracle.")