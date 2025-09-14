from database.DB_connect import DBConnect
from model.driver import Driver
from model.driverResults import DriverResults


class DAO():
    @staticmethod
    def getAllCircuits():
        cnx = DBConnect.get_connection()
        cursor = cnx.cursor(dictionary=True)
        query = """SELECT * 
                    from circuits"""
        cursor.execute(query)

        res = []
        for row in cursor:
            res.append(row)

        cursor.close()
        cnx.close()
        return res

    @staticmethod
    def getAllYears():
        cnx = DBConnect.get_connection()
        cursor = cnx.cursor(dictionary=True)
        query = """select distinct r.`year` 
                    from races r
                    order by r.year desc
                    """
        cursor.execute(query)

        res = []
        for row in cursor:
            res.append(row["year"])

        cursor.close()
        cnx.close()
        return res

    @staticmethod
    def getAllDrivers(minY, maxY):
        cnx = DBConnect.get_connection()
        cursor = cnx.cursor(dictionary=True)
        query = """select distinct d.*
                    from races r, results re, drivers d
                    where r.raceId = re.raceId 
                    and re.driverId = d.driverId 
                    and r.year between %s and %s
                        """
        cursor.execute(query, (minY, maxY))

        res = []
        for row in cursor:
            res.append(Driver(row["driverId"],
                            row["driverRef"],
                            row["number"],
                            row["code"],
                            row["forename"],
                            row["surname"],
                            row["dob"],
                            row["nationality"],
                            row["url"],
                              {}))

        cursor.close()
        cnx.close()
        return res

    @staticmethod
    def getAllResultsByDriverByYear(driverId, minY, maxY):
        cnx = DBConnect.get_connection()
        cursor = cnx.cursor(dictionary=True)
        query = """select distinct re.raceId as raceId, re.`position` as position, re.points as points 
                    from races r, results re, drivers d
                    where r.raceId = re.raceId 
                    and re.driverId = d.driverId 
                    and d.driverId = %s
                    and r.year between %s and %s
                            """
        cursor.execute(query, (driverId, minY, maxY))

        res = []
        for row in cursor:
            res.append(DriverResults(**row))

        cursor.close()
        cnx.close()
        return res