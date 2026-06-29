
import requests

class PostsApi:
    URL_BASE = "https://jsonplaceholder.typicode.com/"

    def get_posts(self):  # En esta peticion traigo todos
        return requests.get(
            f"{self.URL_BASE}/posts"
        )
    
    def get_one_posts(self,post_id): # En esta peticion traigo solo uno
        return requests.get(
            f"{self.URL_BASE}/posts/{post_id}"
        )
    
    def create_posts(self, title, body, user_id): # En esta petición creo un registro
          data= {
               "title": title,
               "body": body,
               "userId": user_id
          }

          return requests.post(
                f"{self.URL_BASE}/posts",
                json=data
            )    