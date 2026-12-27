from test.test_main import client
from main import app
from fastapi import status
from router.auth import get_current_user
from database import sessionlocal
from model import todos

def override_get_current_user():
    return{
        'id' : 1,
        'username' : 'testuser'
    }
def test_todo():
    db = sessionlocal()
    # remove korbo ager 99 ke ,, jeno abar query kora jay
    db.query(todos).filter(todos.id == 99).delete()
    todo = todos(
            id = 99,
            title = 'testing',
            description = 'testing',
            priority = 1,
            completed = True,
            owner_id = 1
    )
    db.add(todo)
    db.commit()

app.dependency_overrides[get_current_user] = override_get_current_user

def test_read_todos():
    resp = client.get('/')
    assert resp.status_code == status.HTTP_200_OK

def test_a_todo():
    resp = client.get('/todo/99')
    assert resp.status_code == status.HTTP_200_OK


def test_create_todos():
    db = sessionlocal() 
    db.query(todos).filter(todos.id == 0).delete()
    db.commit()
    request_data = {
        "id": 0,
        "title": "string",
        "description": "string",
        "priority": 1,
        "completed": True
    }
    resp = client.post('/create',json = request_data)
    assert resp.status_code == status.HTTP_201_CREATED
    assert resp.json() == {'message' : 'To do created successfully'}

def test_create_todos():
    db = sessionlocal() 
    db.query(todos).filter(todos.id == 0).delete()
    db.commit()
    request_data = {
        
        "title": "updated",
        
    }
    resp = client.put('/edit/99',json = request_data)
    assert resp.status_code == status.HTTP_200_OK
    assert resp.json() == {'message' : 'To do updated successfully'}



def test_create_todos():
    resp = client.delete('/delete/99')
    assert resp.status_code == status.HTTP_200_OK
    assert resp.json() == {'message' : 'To do delete successfully'}



