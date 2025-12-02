# using resolved_model self.resolved_model FIXME
# created from response, to create create_db_models.sqlite, with test data
#    that is used to create project
# should run without error in manager 
#    if not, check for decimal, indent, or import issues

import decimal
import logging
import sqlalchemy
from sqlalchemy.sql import func 
from decimal import Decimal
from logic_bank.logic_bank import Rule
from sqlalchemy import create_engine, Column, Integer, String, Float, ForeignKey, Date, DateTime, Numeric, Boolean, Text, DECIMAL
from sqlalchemy.types import *
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy.orm import relationship
from sqlalchemy.orm import Mapped
from datetime import date   
from datetime import datetime
from typing import List


logging.getLogger('sqlalchemy.engine.Engine').disabled = True  # remove for additional logging

Base = declarative_base()  # from system/genai/create_db_models_inserts/create_db_models_prefix.py


from sqlalchemy.dialects.sqlite import *

class TodoItem(Base):
    """description: Model representing an item in a TODO list"""
    __tablename__ = 'todo_item'
    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String, nullable=False)
    description = Column(String)
    due_date = Column(DateTime)
    is_completed = Column(Boolean, default=False)
    category_id = Column(Integer, ForeignKey('category.id'))


# end of model classes


try:
    
    
    # ALS/GenAI: Create an SQLite database
    import os
    mgr_db_loc = True
    if mgr_db_loc:
        print(f'creating in manager: sqlite:///system/genai/temp/create_db_models.sqlite')
        engine = create_engine('sqlite:///system/genai/temp/create_db_models.sqlite')
    else:
        current_file_path = os.path.dirname(__file__)
        print(f'creating at current_file_path: {current_file_path}')
        engine = create_engine(f'sqlite:///{current_file_path}/create_db_models.sqlite')
    Base.metadata.create_all(engine)
    
    
    Session = sessionmaker(bind=engine)
    session = Session()
    
    # ALS/GenAI: Prepare for sample data
    
    
    session.commit()
    todo_item1 = TodoItem(id=1, title="Groceries", description="Buy milk and eggs", due_date=date(2023, 11, 10), is_completed=False, category_id=1)
    todo_item2 = TodoItem(id=2, title="Laundry", description="Do laundry by the weekend", due_date=date(2023, 11, 10), is_completed=False, category_id=2)
    todo_item3 = TodoItem(id=3, title="Homework", description="Finish mathematics homework", due_date=date(2023, 11, 12), is_completed=False, category_id=3)
    todo_item4 = TodoItem(id=4, title="Car Repair", description="Take car to the mechanic", due_date=date(2023, 11, 15), is_completed=False, category_id=4)
    
    
    
    session.add_all([todo_item1, todo_item2, todo_item3, todo_item4])
    session.commit()
    # end of test data
    
    
except Exception as exc:
    print(f'Test Data Error: {exc}')
