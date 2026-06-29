

from pages.posts_api_page import PostsApi
from utils.loggers import logger
import pytest_check as check


api = PostsApi()

def test_get_one_posts():
    logger.info("OBTENIENDO UN POSTS")
   
    response = api.get_one_posts(1)

    assert response.status_code == 200
    check.equal(
        response.status_code,
        200,
        "STATUS INCORRECTO",
       logger.info("CHEQUEANDO QUE DE CODIGO 200") 
    )

    body = response.json()
    check.equal(
        body["id"],  # me va a dar el valor del ID
        1,
        "EL ID NO COINCIDE",
        logger.info("CHEQUEANDO QUE DE EL VALOR DEL ID") 
    )

def test_posts():
    logger.info("OBTENIENDO TODOS LOS POSTS")
   
    response = api.get_posts()
    check.equal(
        response.status_code,
        200,
        "STATUS INCORRECTO",
       logger.info("CHEQUEANDO QUE DE CODIGO 200") 
    )

    posts = response.json()
    check.is_true(
        len(posts) > 0,
        "NO SE OBTUVIERON POST",
        logger.info("CHEQUEANDO QUE HAYA POSTS") 
    )

    check.is_true(
        isinstance(posts,list),
        "LA RESPUESTA NO ES UNA LISTA",
        logger.info("CHEQUEANDO QUE SEA UNA LISTA") 
    )

def test_create_post(post_data):
    logger.info("CREANDO UN POSTS")
    response = api.create_posts(
        post_data["title"],
        post_data["body"],
        post_data["userId"]
    )

    check.equal(
        response.status_code,
        201,
        "ERROR EN LA CREACION DEL POSTS"
    )