import networkx as nx

from database.DAO import DAO


class Model:
    def __init__(self):
        self._grafo = nx.Graph()
        self._allNodes = []

    def getYears(self):
        return DAO.getAllYears()

    def buildGraph(self, minY, maxY):
        self._grafo.clear()
        self._allNodes = DAO.getAllDrivers(minY,maxY)
        for d in self._allNodes:
            res = DAO.getAllResultsByDriverByYear(d.driverId, minY, maxY)
            for row in res:
                d.results[row.raceId] = row
        self._grafo.add_nodes_from(self._allNodes)
        for n1 in self._allNodes:
            for n2 in self._allNodes:
                if n1.driverId < n2.driverId:
                            peso = self.calcolaPesoArco(n1,n2)
                            if peso > 0:
                                self._grafo.add_edge(n1,n2, weight = peso)

    def calcolaPesoArco(self, n1, n2):
        peso = 0
        for r in n1.results.keys():
            res2 = n2.results.get(r)
            if res2 is not None:
                if n1.results[r].points > 0 and n2.results[r].points > 0:
                    peso +=1
        return peso


    def getGraphDetails(self):
        return self._grafo.number_of_nodes(), self._grafo.number_of_edges()

