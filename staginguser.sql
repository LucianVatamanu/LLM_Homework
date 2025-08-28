
CREATE TABLE STAGING.book_summaries (
    id          NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    title       VARCHAR2(255) NOT NULL,
    summary     CLOB NOT NULL
);

CREATE TABLE STAGING.user_queries (
    id NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    question VARCHAR2(500),
    recommended_title VARCHAR2(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO STAGING.book_summaries (title, summary) VALUES (
  '1984',
  'George Orwell’s chilling dystopia imagines a world under constant surveillance where truth is rewritten by the ruling Party. Winston Smith, trapped in this oppressive system, begins to rebel in quiet, dangerous ways. As he seeks truth and love, the weight of totalitarian control threatens to crush him entirely. “War is peace. Freedom is slavery. Ignorance is strength.”'
);

INSERT INTO STAGING.book_summaries (title, summary) VALUES (
  'The Hobbit',
  'J.R.R. Tolkien’s whimsical adventure follows Bilbo Baggins, a humble hobbit unexpectedly swept into a quest to recover treasure from a fearsome dragon. Along the journey, Bilbo faces trolls, goblins, and inner doubts as he discovers his hidden courage. “So comes snow after fire, and even dragons have their endings.”'
);

INSERT INTO STAGING.book_summaries (title, summary) VALUES (
  'Pride and Prejudice',
  'Jane Austen’s timeless romance explores the societal pressures and emotional depth of Elizabeth Bennet and Mr. Darcy. Misjudgments and pride threaten to keep them apart until honesty and self-awareness bring clarity. “I could easily forgive his pride if he had not mortified mine.”'
);

INSERT INTO STAGING.book_summaries (title, summary) VALUES (
  'Fahrenheit 451',
  'In a society where books are outlawed and firemen burn them, Guy Montag slowly awakens to the value of thought and individuality. As he begins to read and question, his world unravels in flames. “It was a pleasure to burn.”'
);

INSERT INTO STAGING.book_summaries (title, summary) VALUES (
  'To Kill a Mockingbird',
  'Harper Lee’s powerful novel recounts a childhood shaped by racial injustice in the Deep South. Young Scout Finch watches her father defend a wrongly accused Black man, learning hard truths about fairness and humanity. “You never really understand a person until you consider things from his point of view.”'
);

INSERT INTO STAGING.book_summaries (title, summary) VALUES (
  'Jane Eyre',
  'Charlotte Brontë’s bold heroine rises from an orphaned childhood to become a fiercely independent woman. Through trials of love, identity, and morality, Jane refuses to compromise her principles. “I am no bird; and no net ensnares me: I am a free human being with an independent will.”'
);

INSERT INTO STAGING.book_summaries (title, summary) VALUES (
  'The Great Gatsby',
  'F. Scott Fitzgerald paints a portrait of Jazz Age excess and longing through Jay Gatsby, whose extravagant lifestyle hides a deep obsession with lost love. Beneath the glitter lies disillusionment and heartbreak. “So we beat on, boats against the current, borne back ceaselessly into the past.”'
);

INSERT INTO STAGING.book_summaries (title, summary) VALUES (
  'Animal Farm',
  'George Orwell’s allegory of revolution gone wrong follows animals who overthrow their human farmer, only to find tyranny in their own ranks. Power corrupts even the most idealistic dreams. “All animals are equal, but some animals are more equal than others.”'
);

INSERT INTO STAGING.book_summaries (title, summary) VALUES (
  'Brave New World',
  'Aldous Huxley envisions a future of genetic engineering and social conditioning where comfort replaces freedom. Bernard Marx questions the cost of this superficial happiness. “But I don’t want comfort. I want God, I want poetry, I want real danger.”'
);

INSERT INTO STAGING.book_summaries (title, summary) VALUES (
  'Wuthering Heights',
  'Emily Brontë’s haunting love story explores the destructive passion between Heathcliff and Catherine on the Yorkshire moors. Their emotional storm affects generations to come. “Whatever our souls are made of, his and mine are the same.”'
);

INSERT INTO STAGING.book_summaries (title, summary) VALUES (
  'Moby-Dick',
  'Herman Melville’s epic follows Captain Ahab’s obsessive hunt for the white whale that maimed him. The voyage becomes a meditation on fate, revenge, and nature’s fury. “Call me Ishmael.”'
);

INSERT INTO STAGING.book_summaries (title, summary) VALUES (
  'Frankenstein',
  'Mary Shelley’s groundbreaking tale tells of Victor Frankenstein, who creates a sentient creature from corpses. Abandoned and shunned, the monster seeks vengeance and connection. “I ought to be thy Adam, but I am rather the fallen angel.”'
);

INSERT INTO STAGING.book_summaries (title, summary) VALUES (
  'Dracula',
  'Bram Stoker’s classic vampire tale begins with Jonathan Harker’s eerie visit to Count Dracula’s castle and spirals into a battle against ancient evil. Gothic horror, seduction, and fear collide. “Listen to them—the children of the night. What music they make!”'
);

INSERT INTO STAGING.book_summaries (title, summary) VALUES (
  'The Catcher in the Rye',
  'J.D. Salinger’s modern classic follows teenage Holden Caulfield as he wanders New York, disillusioned by adult hypocrisy and struggling with grief. “The mark of the immature man is that he wants to die nobly for a cause, while the mark of the mature man is that he wants to live humbly for one.”'
);

INSERT INTO STAGING.book_summaries (title, summary) VALUES (
  'The Picture of Dorian Gray',
  'Oscar Wilde’s only novel follows Dorian Gray, who stays eternally young while his portrait bears the weight of his sins. Beauty, corruption, and consequence intertwine. “The only way to get rid of temptation is to yield to it.”'
);

INSERT INTO STAGING.book_summaries (title, summary) VALUES (
  'The Lord of the Rings',
  'J.R.R. Tolkien’s magnum opus follows Frodo and his companions as they journey to destroy the One Ring and end Sauron’s reign. A tale of friendship, courage, and sacrifice. “Even the smallest person can change the course of the future.”'
);

INSERT INTO STAGING.book_summaries (title, summary) VALUES (
  'The Alchemist',
  'Paulo Coelho’s spiritual fable follows Santiago, a shepherd who dreams of treasure and follows omens across the desert. He discovers that true riches lie in the heart. “And, when you want something, all the universe conspires in helping you to achieve it.”'
);

INSERT INTO STAGING.book_summaries (title, summary) VALUES (
  'Of Mice and Men',
  'John Steinbeck’s tragic novella centers on George and Lennie, two migrant workers with a dream of a better life. Their bond is tested by harsh realities and fate. “Tell me about the rabbits, George.”'
);

INSERT INTO STAGING.book_summaries (title, summary) VALUES (
  'The Old Man and the Sea',
  'Ernest Hemingway’s tale of an aging fisherman battling a great marlin in open waters captures resilience, dignity, and man’s struggle with nature. “A man can be destroyed but not defeated.”'
);

INSERT INTO STAGING.book_summaries (title, summary) VALUES (
  'The Chronicles of Narnia: The Lion, the Witch and the Wardrobe',
  'C.S. Lewis introduces a magical land where four children join the lion Aslan in resisting evil. Through sacrifice and hope, good triumphs. “Once a king or queen of Narnia, always a king or queen of Narnia.”'
);

INSERT INTO STAGING.book_summaries (title, summary) VALUES (
  'The Stranger',
  'Albert Camus explores existentialism through Meursault, a man indifferent to society’s rules who faces death with clarity. “I opened myself to the gentle indifference of the world.”'
);

INSERT INTO STAGING.book_summaries (title, summary) VALUES (
  'A Tale of Two Cities',
  'Charles Dickens contrasts love and revolution in London and Paris during the French Revolution. Sacrifice and rebirth define this powerful narrative. “It is a far, far better thing that I do, than I have ever done.”'
);

INSERT INTO STAGING.book_summaries (title, summary) VALUES (
  'Crime and Punishment',
  'Dostoevsky delves into guilt, redemption, and morality as Raskolnikov commits a murder and faces psychological torment. “Pain and suffering are always inevitable for a large intelligence and a deep heart.”'
);

INSERT INTO STAGING.book_summaries (title, summary) VALUES (
  'Les Misérables',
  'Victor Hugo’s sweeping epic follows Jean Valjean’s quest for redemption while being pursued by the relentless Javert. A story of love, justice, and revolution. “Even the darkest night will end and the sun will rise.”'
);

INSERT INTO STAGING.book_summaries (title, summary) VALUES (
  'A Clockwork Orange',
  'Anthony Burgess’s violent, satirical novel features Alex, a teen forced into psychological conditioning. It questions free will, state power, and morality. “Is it better for a man to have chosen evil than to have good imposed upon him?”'
);

INSERT INTO STAGING.book_summaries (title, summary) VALUES (
  'Slaughterhouse-Five',
  'Kurt Vonnegut’s anti-war novel follows Billy Pilgrim, who becomes “unstuck in time” after surviving Dresden. Surreal and poignant. “So it goes.”'
);

INSERT INTO STAGING.book_summaries (title, summary) VALUES (
  'The Kite Runner',
  'Khaled Hosseini’s debut follows Amir’s journey from guilt to redemption after betraying his friend Hassan in Afghanistan. “For you, a thousand times over.”'
);

INSERT INTO STAGING.book_summaries (title, summary) VALUES (
  'Life of Pi',
  'Yann Martel’s tale of survival places a boy and a tiger on a lifeboat in the Pacific. Faith, story, and resilience define this unique adventure. “I must say a word about fear. It is life’s only true opponent.”'
);

INSERT INTO STAGING.book_summaries (title, summary) VALUES (
  'The Book Thief',
  'Narrated by Death, this novel follows Liesel in Nazi Germany as she finds solace and power in stolen books. “I have hated the words and I have loved them, and I hope I have made them right.”'
);

INSERT INTO STAGING.book_summaries (title, summary) VALUES (
  'Beloved',
  'Toni Morrison’s searing novel tells of Sethe, a former slave haunted by her past and the ghost of her child. “Freeing yourself was one thing, claiming ownership of that freed self was another.”'
);

INSERT INTO STAGING.book_summaries (title, summary) VALUES (
  'The Handmaid’s Tale',
  'Margaret Atwood’s dystopia places Offred in a theocratic regime that reduces women to breeding vessels. A chilling look at authoritarianism. “Nolite te bastardes carborundorum.”'
);

INSERT INTO STAGING.book_summaries (title, summary) VALUES (
  'The Road',
  'Cormac McCarthy’s bleak, beautiful tale follows a father and son across a post-apocalyptic world, clinging to hope and each other. “You forget what you want to remember, and you remember what you want to forget.”'
);

INSERT INTO STAGING.book_summaries (title, summary) VALUES (
  'The Bell Jar',
  'Sylvia Plath’s semi-autobiographical novel explores mental illness and societal pressure through Esther Greenwood. “I took a deep breath and listened to the old brag of my heart: I am, I am, I am.”'
);

INSERT INTO STAGING.book_summaries (title, summary) VALUES (
  'Emma',
  'Jane Austen’s matchmaking heroine meddles in others’ love lives before finding love herself. Witty and charming. “If I loved you less, I might be able to talk about it more.”'
);

INSERT INTO STAGING.book_summaries (title, summary) VALUES (
  'The Color Purple',
  'Alice Walker’s Celie tells her story through letters, rising from abuse to empowerment with the support of women around her. “I think it pisses God off if you walk by the color purple in a field somewhere and don’t notice it.”'
);

INSERT INTO STAGING.book_summaries (title, summary) VALUES (
  'The Call of the Wild',
  'Jack London’s Buck transforms from a domesticated pet to a wild beast as he adapts to life in the Alaskan wilderness. “There is an ecstasy that marks the summit of life, and beyond which life cannot rise.”'
);

SELECT * FROM STAGING.book_summaries;
SELECT COUNT(*) FROM STAGING.book_summaries;
--Truncate table STAGING.book_summaries;
--drop table STAGING.book_summaries;
