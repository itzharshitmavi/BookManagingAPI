from fastapi import FastAPI, Body

app = FastAPI()

BOOKS = [
  {'title': 'Title one', 'author': 'Author one', 'category': 'science'},
  {'title': 'Title two', 'author': 'Author two', 'category': 'science'},
  {'title': 'Title three', 'author': 'Author three', 'category': 'history'},
  {'title': 'Title four', 'author': 'Author four', 'category': 'maths'},
  {'title': 'Title five', 'author': 'Author five', 'category': 'maths'},
  {'title': 'Title six', 'author': 'Author two', 'category': 'maths'},
]

@app.get('/api-endpoint')
async def first_api():
  return{'message': "hello erric"}

@app.get('/books')
async def read_all_books():
  return BOOKS

@app.get('/books/mybook')
async def read_all_book():
  return {'book title' : 'my favourite book'}

@app.get("/book/{dynamic_param}")
async def read_by_param(dynamic_param:str):
  return {'dynamic param' : dynamic_param}

# @app.get('/books/mybook')
# async def read_all_books():
#   return {'book titel' : 'my favourite book'}

@app.get('/book/{book_title}')
async def read_book(book_title:str):
  for book in BOOKS:
    if book.get('title').casefold() == book_title.casefold():
      return book
    
@app.get('/books/')
async def read_cateogry_by_quary(category:str):
  books_to_return=[]
  for book in BOOKS:
    if book.get('category').casefold() == category.casefold():
      books_to_return.append(book)
  return books_to_return

@app.get('/books/{book_aouthor}/')
async def read_author_category_by_query(book_author: str, category: str):
  books_to_return = []
  for book in BOOKS:
    if book.get('author').casefold() == book_author.casefold() and book.get('category').casefold() == category.casefold():
      books_to_return.append(book)
  return books_to_return         

@app.post('/books/create_book')     
async def create_book(new_book= Body()):
  BOOKS.append(new_book)


@app.put('/books/update_books')
async def update_book(update_book=Body()):
  for i in range(len(BOOKS)):
    if BOOKS[i].get('title').casefold() == update_book.get('title').casefold():
      BOOKS[i] == update_book

@app.delete('/books/delete_books/{book_title}')
async def delete_book(book_title: str):
  for i in range(len(BOOKS)):
    if BOOKS[i].get('title').casefold() == book_title.casefold():
      BOOKS.pop(i)
      break

'''
get all the books from specific author using path or query parameters
'''
@app.get('/books/byauthor/{author}')
async def read_books_by_author_path(author: str):
  books_to_return = []
  for book in BOOKS:
    if book.get('author').casefold() == author.casefold():
      books_to_return.append(book)

