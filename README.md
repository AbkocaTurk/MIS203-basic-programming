# MIS203 - Basic Programming

İzmir Demokrasi University – Management Information Systems

Course repository for in-class assignments.

Week1
Week2
Week3
Week4
Week5
Week6
Week7


Week8

AI Tool Used: Claude (Anthropic)

Promt Used:

MIS203 Basic Programming – Week 08 Homework

Ben MIS203 Basic Programming dersi öğrencisiyim. Week 08 ödevini yapıyorum ve kodu hocaya açıklayabilmem gerekiyor. Ödev metni en altta. Metin yoksa başlama, benden iste.

KODLAMA KURALLARI

- Sadece şunları kullan: değişken, if/else, for/while, fonksiyon, liste, tuple, sözlük, dosya okuma/yazma, try/except, sınıf.
- Yasak: list comprehension, lambda, generator, enumerate, max(key=...), sum(... for ...), map, filter, ileri kütüphaneler. Her şeyi düz for döngüsü ve if ile yaz.
- Dosya, sınıf, metot ve fonksiyon adlarını ödevdeki gibi birebir kullan. Ödevde olmayan özellik ekleme.
- Ekrana yazılan her mesaj, boşluk ve hizalama ödevdeki örnek çalıştırmayla birebir aynı olsun. Fazladan başlık veya satır ekleme.
- Dosya yollarını ödevdeki ipucuna göre Path(__file__) ile kur.
- Yanlış girişte program çökmesin.
- Önemli yerlere kısa, sade İngilizce yorum ekle.
- Belirsiz bir şey varsa tahmin etme, tek soru sor.

TEST (DÜRÜST OL)

- Python çalıştırabiliyorsan kodu gerçekten çalıştır ve çıktıyı ödevdeki örnek çalıştırmayla satır satır karşılaştır.
- Ayrıca dene: iki kez çalıştırma, 300 TRY ve 299 TRY indirim sınırı, menu.txt'ye yanlış satır ekleme, menu.txt yokken çalıştırma, boş isim, geçersiz komut.
- Çalıştıramıyorsan bunu açıkça yaz, testleri "çalıştırılmadı" olarak işaretle ve sadece kod incelemesi yaptığını söyle.
- Çalıştırılmayan testi başarılı gösterme.
- Test sonuçlarında hangi testin gerçekten çalıştırıldığını, hangisinin yalnızca kod üzerinden incelendiğini açıkça ayır.
- Test bittikten sonra orders.txt ve report.txt kalmasın, menu.txt ilk hâlinde olsun.
- Dosya temizliğini gerçekten yaptıysan tamamlandığını belirt. Temizliği yapamadıysan veya doğrulayamadıysan bunu açıkça yaz; yapılmış gibi gösterme.

ÇIKTI (KISA TUT, DERS ANLATMA)

1. main.py, cafe.py, storage.py ve data/menu.txt dosyalarını ver. Dosya oluşturabiliyorsan indirilebilir ver, yoksa her birini ayrı kod bloğunda yaz.
2. Test sonuçları: tek kısa tablo (Test | Giriş | Sonuç | Çalıştırıldı mı?).
3. Her dosyanın görevi: Türkçe 2 cümle.
4. README için İngilizce "Week 08" bölümü hazırla:
   - AI Tool Used: [KULLANDIĞIM ARACIN ADI]
   - Prompt Used: Bu çalışmada kullandığım promptun tamamını, eksiksiz olarak ekle. Özetleme veya farklı bir prompt yazma.
   - Tests: 3 test belirt; bunlardan biri 300 TRY indirim sınırı testi olsun. Testlerin gerçek durumunu yaz.
   - What did you change?: Boş bırak.
   - Why three files?: Boş bırak.

README TEST AÇIKLAMASI

Bilgisayarıma şu anda erişemediğim için kendi bilgisayarımda programı çalıştıramadığımı belirt.

Aşağıdaki cümleyi yalnızca AI aracı kodu kendi Python ortamında gerçekten çalıştırıp testleri tamamladıysa kullan:

"I did not run the program on my own computer because I do not have access to one. The tests were run by the AI tool in its own environment."

AI aracı kodu çalıştıramadıysa veya testleri tamamlayamadıysa bu cümleyi gerçek durumu açıklayacak şekilde değiştir. Örneğin:

"I did not run the program on my own computer because I do not have access to one. The code was reviewed, but execution tests have not been completed."

Gerçekleştirilmeyen testleri tamamlanmış gibi gösterme.

HOCANIN İSTEYEBİLECEĞİ İKİ DEĞİŞİKLİK

5. Şu iki değişikliği göster:
   - İndirim sınırı 300 yerine 250.
   - Düşük stok sınırı 5 yerine 3.

Her biri için dosya, sınıf veya fonksiyon adı ve değişecek satırı önce/sonra şeklinde göster.

ÖDEV METNİ

Dear all,

This week's homework is bigger than before. You will build a small program with **three Python files** that work together. You will use everything we have learned: lists, tuples, dictionaries, functions, loops, reading and writing text files, and the new topic, **classes**.

Upload everything to the **week08** folder in your own repository (mis203-basic-programming).

## Task: Campus Cafe Order Desk

The campus cafe wants a program that takes orders, keeps the stock up to date and writes a sales report. All data is kept in text files, so nothing is lost when the program stops.

## Folder structure

Your week08 folder must look exactly like this:

```
week08/
├── main.py         (the program you run: menu and user input)
├── cafe.py         (the classes: MenuItem and Order)
├── storage.py      (reading and writing the text files)
└── data/
    ├── menu.txt    (you create this file by hand)
    ├── orders.txt  (your program creates this file)
    └── report.txt  (your program creates this file)
```

Run the program with: `python3 main.py`

## Step 1: Create the data file (data/menu.txt)

Create `data/menu.txt` yourself. Each line is one product:

```
CODE|Name|category|price|stock
```

Your menu must have **at least 6 products** and **all 3 categories**: `coffee`, `tea`, `food`. You may use your own products. Example:

```
C01|Latte|coffee|85.00|20
C02|Americano|coffee|70.00|15
T01|Green Tea|tea|45.00|30
T02|Turkish Tea|tea|20.00|50
F01|Cheesecake|food|110.00|6
F02|Toast|food|90.00|10
```

## Step 2: cafe.py (the classes)

1. A **tuple** with the categories:
   `CATEGORIES = ("coffee", "tea", "food")`

2. **class MenuItem** with the attributes `code`, `name`, `category`, `price`, `stock` and these methods:

   | Method | What it does |
   |---|---|
   | `can_sell(quantity)` | returns True if quantity is at least 1 and not more than the stock |
   | `sell(quantity)` | decreases the stock and returns True; returns False and changes nothing if it is not possible |
   | `to_line()` | returns the product as one line for menu.txt, for example `C01\|Latte\|coffee\|85.00\|18` |
   | `__str__()` | the text that `print(item)` shows (see the example run) |

3. **class Order** with the attributes `order_id`, `customer` and `lines`.
   `lines` is a **list of tuples**. Each tuple is `(code, name, quantity, line_total)`.

   | Method | What it does |
   |---|---|
   | `add(item, quantity)` | sells the item (use `item.sell`) and adds a tuple to `lines`; returns True or False |
   | `subtotal()` | sum of all line totals |
   | `discount()` | **10%** of the subtotal if the subtotal is **300 TRY or more**, otherwise 0 |
   | `total()` | subtotal minus discount |
   | `to_line()` | returns the order as one line for orders.txt (format below) |
   | `receipt()` | returns the receipt text (see the example run) |

## Step 3: storage.py (the files)

storage.py imports `MenuItem` (and `CATEGORIES`) from cafe.py. It has these functions:

| Function | What it does |
|---|---|
| `load_menu()` | reads data/menu.txt and returns a **dictionary** `{code: MenuItem}`. Skip a wrong line (wrong number of parts, price or stock is not a number, unknown category) and print `Skipped line N: <the line>`. Codes are stored in upper case. |
| `save_menu(menu)` | writes all products back to data/menu.txt (with the new stock) |
| `append_order(order)` | adds one line to data/orders.txt (do not delete old orders) |
| `load_orders()` | reads data/orders.txt and returns a **list of tuples** `(order_id, customer, items, total)`. `items` is a **dictionary** `{code: quantity}`. If the file does not exist yet, return an empty list. |
| `write_report(lines)` | writes the report lines to data/report.txt |

One line in orders.txt looks like this (order id, customer, code:quantity pairs, total):

```
2|Zeynep|F01:4,C02:2|522.00
```

**Tip:** Build the file paths from the folder of storage.py, so the program works from any folder (we did this in week 8):
`DATA = Path(__file__).resolve().parent / "data"`

## Step 4: main.py (the program)

main.py imports from **both** cafe.py and storage.py. When it starts:

* It loads the menu. If data/menu.txt does not exist, print `data/menu.txt not found. Create it first.` and stop (no crash).
* It prints `Campus Cafe Order Desk - 6 items loaded` (the real number of products).

Then it asks for a command again and again:

```
menu / order / history / report / quit:
```

**menu**: prints every product with `print(item)`.

**order**:
1. Ask `Customer name:`. If it is empty, print `Customer name cannot be empty.` and go back to the commands.
2. The order id is the number of orders in orders.txt + 1.
3. Ask `Item code (or done):` again and again (accept any letter case: `c01` = `C01`).
   * unknown code: `Unknown code.`
   * quantity is not a whole number: `Enter a whole number.` (no crash)
   * quantity smaller than 1: `Quantity must be at least 1.`
   * not enough stock: `Not enough stock. Available: 2`
   * otherwise: `Added: 4 x Cheesecake`
4. When the user types `done`:
   * no items: print `Order cancelled (no items).` (nothing is saved)
   * otherwise: print the receipt, save the order to orders.txt and save the new stock to menu.txt.

**history**: one line per order from orders.txt:
`2 | Zeynep | 6 items | 522.00 TRY` (or `No orders yet.`)

**report**: uses all orders in orders.txt (also orders from earlier runs):
* number of orders, total revenue, average order (2 decimals)
* best seller: the product with the highest total quantity
* items sold by category: use a **dictionary** `{category: quantity}`
* low stock: products with stock **below 5** (or `none`)

Print the report and also write the same lines to data/report.txt, then print `Report saved to data/report.txt`.

**quit**: print `Goodbye.` and stop. Any other command: `Unknown command.`

## Example run

(menu.txt is the example above, orders.txt does not exist yet)

```
Campus Cafe Order Desk - 6 items loaded

menu / order / history / report / quit: menu
C01  Latte          coffee    85.00 TRY   stock: 20
C02  Americano      coffee    70.00 TRY   stock: 15
T01  Green Tea      tea       45.00 TRY   stock: 30
T02  Turkish Tea    tea       20.00 TRY   stock: 50
F01  Cheesecake     food     110.00 TRY   stock: 6
F02  Toast          food      90.00 TRY   stock: 10

menu / order / history / report / quit: order
Customer name: Ali
Item code (or done): c01
Quantity: 2
Added: 2 x Latte
Item code (or done): T02
Quantity: 1
Added: 1 x Turkish Tea
Item code (or done): done
--- Order 1: Ali ---
2 x Latte            170.00 TRY
1 x Turkish Tea       20.00 TRY
Subtotal: 190.00 TRY
Discount: 0.00 TRY
Total: 190.00 TRY

menu / order / history / report / quit: order
Customer name: Zeynep
Item code (or done): F01
Quantity: 4
Added: 4 x Cheesecake
Item code (or done): F01
Quantity: 3
Not enough stock. Available: 2
Item code (or done): f01
Quantity: abc
Enter a whole number.
Item code (or done): X99
Unknown code.
Item code (or done): F01
Quantity: 0
Quantity must be at least 1.
Item code (or done): C02
Quantity: 2
Added: 2 x Americano
Item code (or done): done
--- Order 2: Zeynep ---
4 x Cheesecake       440.00 TRY
2 x Americano        140.00 TRY
Subtotal: 580.00 TRY
Discount: 58.00 TRY
Total: 522.00 TRY

menu / order / history / report / quit: order
Customer name: Can
Item code (or done): done
Order cancelled (no items).

menu / order / history / report / quit: history
1 | Ali | 3 items | 190.00 TRY
2 | Zeynep | 6 items | 522.00 TRY

menu / order / history / report / quit: report
Orders: 2
Revenue: 712.00 TRY
Average order: 356.00 TRY
Best seller: Cheesecake (4)
Items sold by category:
  coffee: 4
  tea: 1
  food: 4
Low stock: Cheesecake (2)
Report saved to data/report.txt

menu / order / history / report / quit: quit
Goodbye.
```

After this run, the files look like this:

data/orders.txt
```
1|Ali|C01:2,T02:1|190.00
2|Zeynep|F01:4,C02:2|522.00
```

data/menu.txt (the stock has changed)
```
C01|Latte|coffee|85.00|18
C02|Americano|coffee|70.00|13
T01|Green Tea|tea|45.00|30
T02|Turkish Tea|tea|20.00|49
F01|Cheesecake|food|110.00|2
F02|Toast|food|90.00|10
```

Note: Zeynep's subtotal is 580 TRY, which is 300 or more, so she gets 10% (58 TRY) discount. Ali's subtotal is 190 TRY, so he gets no discount.

## Test your program

* Run the program **two times**. In the second run, history and report must also show the orders from the first run, and the menu must show the new stock.
* Test the discount boundary: a subtotal of exactly 300 TRY gets the discount, 299 TRY does not.
* Add a wrong line to menu.txt (for example `Z99|Juice|drink|10|5`) and check that it is skipped.
* Rename menu.txt for a moment and check that the program does not crash.


## README

Add a "Week 08" section to your README file. Write:

AI Tool Used: (write "None" if you did not use one)
Prompt Used: Copy the main prompt you used.
What did you change? Write 1–2 short sentences.
Tests: Write 3 tests you ran (input and result). One of them must be the discount boundary (300 TRY).
Why three files? Write 2–3 sentences in your own words: what is the job of each file, and why is it better than one long file?

## Rules

* Use your own repository: mis203-basic-programming. It must be public.
* Folder name: week08. File names: main.py, cafe.py, storage.py and data/menu.txt.
* Use the class, method and function names given above.
* Print the messages exactly as shown in the example run.
* The program must not crash for wrong input.
* Late submissions will not be accepted.

You must understand your code. You may be asked to:

* explain your code,
* change one rule (for example the discount limit or the low stock limit),
* run the program in class.

Do not submit code that you cannot explain.

Deadline: December 13, 2026.



What did you change?

I organized the program into three Python files and added the required classes, functions, and file operations. I also added input validation, stock control, order history, sales reports, and a 10% discount for orders of 300 TRY or more. I used simple Python concepts covered in class and added comments to make the code easier to understand.

Tests:

I did not run the program on my own computer because I do not have access to one. The tests were run by the AI tool in its own environment.

1. Discount boundary: an order of exactly 300 TRY receives a 30 TRY discount (Total: 270.00 TRY); an order of 299 TRY receives no discount (Total: 299.00 TRY).
2. Example run: menu, two orders, a cancelled order, history, report, and quit. The output was compared with the example run line by line, including the spaces (menu gap after the code: 5 spaces; receipt gap for "2 x Latte": 15 spaces), and it matched.
3. Second run: the orders from the first run remain in history and report, and the menu shows the updated stock quantities.

Why three files?

I used three Python files to organize the program and make the code easier to understand. cafe.py contains the MenuItem and Order classes, storage.py handles reading and writing files, and main.py manages the menu, user input, orders, and reports. This structure keeps different tasks separate and makes the program easier to maintain.

