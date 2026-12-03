import networkx as nx
from database.dao import DAO
from model.stazione import Stazione


class Model:
    def __init__(self):
        self.G = nx.Graph()

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        # TODO
        dao = DAO()
        lista_collegamenti = []
        self.G.clear()

        for collegamento in dao.get_collegamenti():
            nuovo_collegamento=[]
            for stazione_1 in dao.get_stazioni():
                if stazione_1.id == collegamento[0]:
                    nuovo_collegamento.append(stazione_1)

            for stazione_2 in dao.get_stazioni():
                if stazione_2.id == collegamento[1]:
                    nuovo_collegamento.append(stazione_2)

                nuovo_collegamento.append()


        for collegamento_di_alessandro_toso in lista_collegamenti:
            if collegamento_di_alessandro_toso[2] < year:
                self.G.add_edge(collegamento_di_alessandro_toso[0], collegamento_di_alessandro_toso[1])


        return self.G

    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        # TODO
        dao = DAO()
        lista_stazioni_presenti = []
        for id_stazione in self.G.nodes:
            for stazione in dao.get_stazioni():
                if stazione.id == id_stazione:
                    lista_stazioni_presenti.append(stazione)

        #print(lista_stazioni_presenti)

        return lista_stazioni_presenti

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        # TODO
        vicini = 0
        for vicini in self.G.neighbors(node):
            vicini+=1

        return vicini

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        # TODO
        numero_componenti=nx.number_connected_components(self.G)
        return numero_componenti

    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """

        # TODO
        a = self.get_reachable(start)
        print(a)
