# פרויקט פייתון מונופול בטרמינל

כתבו משחק לשני שחקנים על לוח של 24 משבצות. השחקנים מתקדמים בתורות, קונים נכסים ומשלמים שכירות ליריב. המשחק מסתיים כשאחד מהם פושט רגל.

# **מהלך המשחק**

בקשו את שמות שני השחקנים והציבו אותם במשבצת ההתחלה. כל שחקן מתחיל עם 1,500 ₪. שחקן 1 מתחיל והשחקנים מתחלפים אחרי כל תור.

בתחילת התור הציגו את שם השחקן ואת היתרה שלו. כשהוא לוחץ Enter, הטילו שתי קוביות, כל אחת עם תוצאה בין 1 ל־6, והזיזו אותו לפי הסכום. הציגו את תוצאות הקוביות ואת שם המשבצת שבה נחת.

אחרי המשבצת האחרונה חוזרים לתחילת הלוח. שחקן שעובר במשבצת ההתחלה או נוחת עליה מקבל 200 ₪ פעם אחת באותו תור.

# **פעולות לפי המשבצת**

**נכס פנוי** — אם לשחקן יש מספיק כסף, הציגו את המחיר ושאלו אם הוא רוצה לקנות. בקלט y הפחיתו את המחיר מהיתרה ועדכנו את הבעלות. בקלט n הנכס נשאר פנוי. בכל קלט אחר שאלו שוב.

**נכס של היריב** — העבירו מהשחקן הנוכחי לבעל הנכס את דמי השכירות שבשדה rent.

**מס** — הפחיתו מהיתרה של השחקן את הסכום שבשדה amount.

**חניה חופשית או נכס של השחקן עצמו** — התור מסתיים ללא תשלום.

**התחלה** — העניקו 200 ₪ לפי כלל המעבר והנחיתה.

# **סיום המשחק**

בסוף כל תור שהושלם הציגו את היתרות של שני השחקנים. אם לשחקן אין מספיק כסף לתשלום חובה, הוא פושט רגל והיריב מנצח. שחקן שיש לו בדיוק את הסכום לתשלום משלם וממשיך עם יתרה של 0 ₪.

# **בונוס לבחירה**

לך לכלא — הוסיפו משבצת ששולחת את השחקן לכלא וגורמת לו לדלג על התור הבא.

כרטיסי הפתעה — הוסיפו משבצת שבה בוחרים באקראי כרטיס מתוך רשימת מילונים. כל כרטיס מכיל הודעה וסכום שהשחקן מקבל או משלם.

# **נתוני לוח המשחק**

העתיקו את הרשימה הבאה לתוכנית. כל מילון מייצג משבצת, ומיקום השחקן הוא האינדקס שלה ברשימה. ערים ותחנות רכבת הן נכסים שאפשר לקנות. השדה owner מתחיל בערך None ומתעדכן למספר השחקן שקנה את הנכס, 1 או 2\.

board \= \[  
    {"name": "Start", "type": "start"},

    {"name": "Kiryat Shmona", "type": "property", "price": 60, "rent": 15, "owner": None},

    {"name": "Safed", "type": "property", "price": 80, "rent": 20, "owner": None},

    {"name": "Tiberias", "type": "property", "price": 100, "rent": 25, "owner": None},

    {"name": "Income Tax", "type": "tax", "amount": 150},

    {"name": "Galilee Train Station", "type": "property", "price": 200, "rent": 50, "owner": None},

    {"name": "Acre", "type": "property", "price": 120, "rent": 30, "owner": None},

    {"name": "Nahariya", "type": "property", "price": 140, "rent": 35, "owner": None},

    {"name": "Karmiel", "type": "property", "price": 140, "rent": 35, "owner": None},

    {"name": "Haifa", "type": "property", "price": 180, "rent": 45, "owner": None},

    {"name": "Hadera", "type": "property", "price": 180, "rent": 45, "owner": None},

    {"name": "Netanya", "type": "property", "price": 200, "rent": 50, "owner": None},

    {"name": "Free Parking", "type": "parking"},

    {"name": "Ashkelon", "type": "property", "price": 220, "rent": 55, "owner": None},

    {"name": "Ashdod", "type": "property", "price": 240, "rent": 60, "owner": None},

    {"name": "Beer Sheva", "type": "property", "price": 260, "rent": 65, "owner": None},

    {"name": "Municipal Tax", "type": "tax", "amount": 100},

    {"name": "Gush Dan Train Station", "type": "property", "price": 200, "rent": 50, "owner": None},

    {"name": "Rehovot", "type": "property", "price": 260, "rent": 65, "owner": None},

    {"name": "Rishon LeZion", "type": "property", "price": 280, "rent": 70, "owner": None},

    {"name": "Ramat Gan", "type": "property", "price": 300, "rent": 75, "owner": None},

    {"name": "Herzliya", "type": "property", "price": 320, "rent": 80, "owner": None},

    {"name": "Tel Aviv-Yafo", "type": "property", "price": 350, "rent": 90, "owner": None},

    {"name": "Jerusalem", "type": "property", "price": 400, "rent": 100, "owner": None},  
\]

# **דוגמת פלט בטרמינל**

\=== Monopoly \===  
Noa's turn \| Balance: 1500 NIS  
Press Enter to roll  
Dice: 1 \+ 2 \= 3 \| Landed on: Tiberias  
Buy Tiberias for 100 NIS? \[y/n\]: y  
Noa bought Tiberias.  
Balances: Noa 1400 NIS \| Daniel 1500 NIS

Daniel's turn \| Balance: 1500 NIS  
Press Enter to roll  
Dice: 2 \+ 1 \= 3 \| Landed on: Tiberias  
Daniel paid Noa 25 NIS in rent.  
Balances: Noa 1425 NIS \| Daniel 1475 NIS

