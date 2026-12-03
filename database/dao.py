from database.DB_connect import DBConnect
from model.stazione import Stazione

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO

    def get_collegamenti(self):

        cnx = DBConnect.get_connection()
        cursor = cnx.cursor()

        query='''select t.id_stazione1, t.id_stazione2, t.anno  
                    from tratta t'''

        cursor.execute(query)

        lista_collegamenti=[]

        for row in cursor:
            lista_collegamenti.append([int(row[0]), int(row[1]), int(row[2])])

        cursor.close()
        cnx.close()

        return lista_collegamenti

    def get_stazioni(self):

        cnx = DBConnect.get_connection()
        cursor = cnx.cursor()

        query='''select * from stazione'''

        cursor.execute(query)

        lista_stazioni=[]
        for row in cursor:
            lista_stazioni.append(Stazione(*row))

        cursor.close()
        cnx.close()

        return lista_stazioni