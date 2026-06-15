from utils.fake_lib import fake

def gen_random_num(min_num=1, max_num=10):
    return fake.random_int(min=min_num, max=max_num)

def create_cart_payload():
    return {
        "userId": gen_random_num(),
        "products":[
            {
                "id":gen_random_num(1,200),
                "quantity":gen_random_num(1,10)
            }
            for _ in range(gen_random_num(1,5))
        ]
    }

def update_cart_payload():
    return {
        "merge": True,
        "products": [
            {
                "id": gen_random_num(1, 200),
                "quantity": gen_random_num(1, 10)
            }
            for _ in range(gen_random_num(1, 5))
        ]
    }

CART_ADD_DATA = {
    "userId": 1,
    "products": [
      {
        "id": 144,
        "quantity": 4
      },
      {
        "id": 98,
        "quantity": 1
      }
    ]
  }