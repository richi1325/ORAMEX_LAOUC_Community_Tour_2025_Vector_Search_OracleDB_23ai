import oci
import os
import array
import numpy as np
import oracledb
import base64
from typing import List
from dotenv import load_dotenv

load_dotenv()

connection_config = {
    "user": os.getenv("ORACLE_ADB_USER"),
    "password": os.getenv("ORACLE_ADB_PASSWORD"),
    "dsn": os.getenv("ORACLE_ADB_DSN"),
    "config_dir": os.getenv("WALLET_ADB_LOCATION"),
    "wallet_location": os.getenv("WALLET_ADB_LOCATION"),
    "wallet_password": os.getenv("WALLET_ADB_PASSWORD")
}
OCI_CONFIG_PATH = os.getenv("OCI_CONFIG_PATH") 
COMPARTMENT_ID = os.getenv("COMPARTMENT_ID")
CONFIG_PROFILE = os.getenv("CONFIG_PROFILE")
SERVICE_ENDPOINT = os.getenv("SERVICE_ENDPOINT")
TEXT_EMBED_MODEL = os.getenv("MODEL_ID")

def format_embedding(vector: List[float]) -> array.array:
    """Convierte un vector al formato array.array('f') requerido por la BD."""
    return array.array('f', np.array(vector, dtype='float32'))

def get_image_embedding(image_path: str) -> list:
    # Cargar imagen y convertir a base64
    with open(image_path, "rb") as img_file:
        img_base64 = f"data:image/png;base64," + base64.b64encode(img_file.read()).decode("utf-8")
    # Configuración OCI
    config = oci.config.from_file(OCI_CONFIG_PATH, CONFIG_PROFILE)
    endpoint = SERVICE_ENDPOINT
    generative_ai_inference_client = oci.generative_ai_inference.GenerativeAiInferenceClient(
        config = config,
        service_endpoint = endpoint,
        retry_strategy = oci.retry.NoneRetryStrategy(),
        timeout = (10, 240)
    )

    # Detalles para embedding de imagen
    embed_image_detail = oci.generative_ai_inference.models.EmbedTextDetails(
        input_type = "IMAGE"
    )
    embed_image_detail.serving_mode = oci.generative_ai_inference.models.OnDemandServingMode(
        model_id = TEXT_EMBED_MODEL
    )
    embed_image_detail.inputs = [img_base64]
    embed_image_detail.truncate = "NONE"
    embed_image_detail.compartment_id = COMPARTMENT_ID
    # Obtener embedding
    embed_image_response = generative_ai_inference_client.embed_text(embed_image_detail)
    return embed_image_response.data.embeddings[0]

def insert_database(asset):
    conn = oracledb.connect(**connection_config)
    cur = conn.cursor()
    
    try:
        img_name = asset
        embedding_img = format_embedding(get_image_embedding(asset))
        folio_var = cur.var(str, 30) # Variable para recuperar el FOLIO
        print(embedding_img)
        cur.execute("""
            INSERT INTO image_embedding(nombre_imagen, embedding_imagen)
            VALUES (:1, :2)
            RETURNING FOLIO INTO :3
        """, [img_name, embedding_img, folio_var])
        
        folio_id = folio_var.getvalue()[0]

        conn.commit()
        return folio_id
    except Exception as e:
        conn.rollback()
        raise e
    finally:
        cur.close()
        conn.close()

if __name__ == '__main__':
    insert_database("assets/house1.jpeg")
    insert_database("assets/house2.jpeg")
    