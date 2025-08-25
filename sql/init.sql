CREATE TABLE image_embedding (
    folio                  VARCHAR2(20) PRIMARY KEY,
    nombre_imagen          VARCHAR2(150) NOT NULL,
    embedding_imagen       VECTOR
);



























CREATE SEQUENCE image_embedding_seq
  START WITH 1
  INCREMENT BY 1
  NOCACHE;

CREATE OR REPLACE TRIGGER image_embedding_folio
BEFORE INSERT ON image_embedding
FOR each ROW
BEGIN
  IF :new.folio IS NULL THEN
    :new.folio := 'IMG' || TO_CHAR(image_embedding_seq.NEXTVAL, 'FM0000000');
  END IF;
END;