from sqlalchemy import create_engine, MetaData
from sqlalchemy import Column, Table
from sqlalchemy.types import Integer, Unicode, UnicodeText, Date
from sqlalchemy.schema import ForeignKey
from sqlalchemy import insert, select, update, delete
from datetime import date

# Create engin
engin = create_engine('sqlite:///sql_alchemy/Library.db', echo=True)

# Bridge between database and models
metadata = MetaData()

# readers table model
table_readers = Table('readers', metadata,
                      Column('id_reader', Integer, primary_key=True, autoincrement=True),
                      Column('name_reader', Unicode(255), unique=True, nullable=False),
                      Column('age_reader', Integer),
                      Column('sex_reader', Unicode(255)),
                      Column('first_visit', Date)
                      )


# books table model
table_books = Table('books', metadata,
                    Column('id_book', Integer, primary_key=True, autoincrement=True),
                    Column('name_book', Unicode(255), unique=True, nullable=False),
                    Column('short_description', UnicodeText),
                    Column('author_book', Unicode(255)),
                    Column('year_of_public', Integer),
                    Column('count_pages', Integer)
                    )


# orders table model
table_orders = Table('orders', metadata,
                     Column('id_order', Integer, primary_key=True, autoincrement=True),
                     Column('id_reader', Integer, ForeignKey('readers.id_reader')),
                     Column('id_book', Integer, ForeignKey('books.id_book')),
                     Column('date_of_renting_book', Date),
                     Column('date_of_returning_book', Date)
                    )

# Create table
# table_readers.create(engin)
# table_books.create(engin)
# table_orders.create(engin)
# metadata.create_all(engin)


readers_data = [
    {
        "name_reader": "John Smith",
        "age_reader": 28,
        "sex_reader": "male",
        "first_visit": date(2023, 1, 15)
    },
    {
        "name_reader": "Maria Johnson",
        "age_reader": 35,
        "sex_reader": "female",
        "first_visit": date(2022, 7, 20)
    },
    {
        "name_reader": "Alexander Davis",
        "age_reader": 42,
        "sex_reader": "male",
        "first_visit": date(2023, 2, 10)
    }
]


books_data = [
    {
        "name_book": "The Master and Margarita",
        "short_description": "A classic novel about the Devil's visit to Moscow.",
        "author_book": "Mikhail Bulgakov",
        "year_of_public": 1967,
        "count_pages": 480
    },
    {
        "name_book": "1984",
        "short_description": "A dystopian novel about a totalitarian regime and the loss of individuality.",
        "author_book": "George Orwell",
        "year_of_public": 1949,
        "count_pages": 328
    },
    {
        "name_book": "The Chronicles of Narnia: The Lion, the Witch and the Wardrobe",
        "short_description": "A fantasy novel about children's journey to a magical land.",
        "author_book": "C.S. Lewis",
        "year_of_public": 1950,
        "count_pages": 206
    }
]


orders_data = [
    {
        "id_reader": 1,
        "id_book": 2,
        "date_of_renting_book": date(2023, 3, 20),
        "date_of_returning_book": date(2023, 4,  5)
    },
    {
        "id_reader": 2,
        "id_book": 1,
        "date_of_renting_book": date(2023, 4, 10),
        "date_of_returning_book": None
    },
    {
        "id_reader": 3,
        "id_book": 3,
        "date_of_renting_book": date(2023, 5, 1),
        "date_of_returning_book": date(2023, 5, 15)
    }
]


def db_connect():
    '''
    Function which connect to database
    '''
    return engin.connect()


def insert_info_into_db(table_name, information):
    '''
    Function which insert information into database
    '''
    try:
        # connect to db
        connection_to_db = db_connect()

        # insert data
        connection_to_db.execute((insert(table_name).values(information)))
    except Exception as e:
        if connection_to_db:
            # unroll changes
            connection_to_db.rollback()
        print(f'Something went wrong: {e}')
    else:
        # apply changes
        connection_to_db.commit()
        print('All data insert to database')
    finally:
        if connection_to_db:
            # close connection with db
            connection_to_db.close()

# Insert info into tables
# insert_info_into_db(table_readers, readers_data)
# insert_info_into_db(table_books, books_data)
# insert_info_into_db(table_orders, orders_data)


def show_all_rows_into_table(name_table_to_show):
    try:
        # connect to db
        connection_to_db = db_connect()

        # select data from table
        rows = connection_to_db.execute(select(name_table_to_show))
    except Exception as e :
        print(f'Something went wrong {e}')
    else:
        # show all rows
        for row in rows:
            print(row)
    finally:
        connection_to_db.close()

# show_all_rows_into_table(table_readers)
# show_all_rows_into_table(table_books)
# show_all_rows_into_table(table_orders)


def update_info_into_row_table(name_table, column_to_update, value_to_find, information):
    '''
    Function which update data into table
    '''
    try:
        # connect to database
        connect_to_db = db_connect()

        # update column into table
        connect_to_db.execute(update(name_table).where(getattr(name_table.c, column_to_update) == value_to_find).values(information))
    
    except Exception as e:
        print(f'Something went wrong {e}')

    else:
        # apply changes
        connect_to_db.commit()
        print(f'Update {column_to_update}: {information}')

    finally:
        # close connection with database
        connect_to_db.close()


# data to update
update_info_table_orders = {
    "id_reader": 2,
    "id_book": 1,
    "date_of_renting_book": date(2023, 4, 10),
    "date_of_returning_book": date(2023, 6, 2)
    }

# update information into table_orders
# update_info_into_row_table(table_orders, 'id_order', 2, update_info_table_orders)


def delete_row_into_table(name_table, column_to_delete, value_to_find):
    try:
        # connect to database
        connect_to_db = db_connect()

        # delete column into table
        connect_to_db.execute(delete(name_table).where(getattr(name_table.c, column_to_delete) == value_to_find))
    
    except Exception as e:
        print(f'Something went wrong {e}')
    
    else:
        # apply changes
        connect_to_db.commit()

        print(f'Delete column from {name_table}')

    finally:
        # close connection with database
        connect_to_db.close()

# delete row with id==2 into table_orders
# delete_row_into_table(table_orders, 'id_order', 2)
