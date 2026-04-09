from pathlib import Path
import sqlite3


class MinutasService:
    DB_PATH = Path(__file__).resolve().parents[2] / "data" / "fixtures" / "minutas.db"

    @classmethod
    def _get_connection(cls):
        return sqlite3.connect(cls.DB_PATH)

    @classmethod
    def buscar_minutas(cls, area_derecho_id=None, tipo_documento_id=None, extension=None):
        query = """
            SELECT m.id, m.archivo, m.extension, a.nombre as area, t.nombre as tipo
            FROM minutas m
            JOIN areas_derecho a ON m.area_derecho_id = a.id
            JOIN tipos_documento t ON m.tipo_documento_id = t.id
            WHERE 1=1
        """
        params = []

        if area_derecho_id:
            query += " AND m.area_derecho_id = ?"
            params.append(area_derecho_id)

        if tipo_documento_id:
            query += " AND m.tipo_documento_id = ?"
            params.append(tipo_documento_id)

        if extension:
            query += " AND m.extension = ?"
            params.append(extension)

        with cls._get_connection() as conn:
            cursor = conn.execute(query, params)
            rows = cursor.fetchall()

        return [
            {
                "id": row[0],
                "archivo": row[1],
                "extension": row[2],
                "area": row[3],
                "tipo": row[4],
            }
            for row in rows
        ]

    @classmethod
    def buscar_por_nombre(cls, texto: str):
        query = """
            SELECT m.id, m.archivo, m.extension, a.nombre as area, t.nombre as tipo
            FROM minutas m
            JOIN areas_derecho a ON m.area_derecho_id = a.id
            JOIN tipos_documento t ON m.tipo_documento_id = t.id
            WHERE m.archivo LIKE ?
        """

        with cls._get_connection() as conn:
            cursor = conn.execute(query, (f"%{texto}%",))
            rows = cursor.fetchall()

        return [
            {
                "id": row[0],
                "archivo": row[1],
                "extension": row[2],
                "area": row[3],
                "tipo": row[4],
            }
            for row in rows
        ]