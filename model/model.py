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

        self.G.clear()

        for collegamento in dao.get_collegamenti():
            if collegamento[2] <= year:
                for stazione in dao.get_stazioni():
                    if collegamento[0] == stazione.id:
                        collegamento[0] = stazione

                    if collegamento[1] == stazione.id:
                        collegamento[1] = stazione

                self.G.add_edge(collegamento[0], collegamento[1])

        return self.G

    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        # TODO
        lista_stazioni_presenti = []
        for stazione in self.G.nodes:
            lista_stazioni_presenti.append(stazione)

        return sorted(lista_stazioni_presenti, key = lambda stazione:stazione.id )


    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        # TODO
        vicini = 0
        vicini = [n for n in self.G.neighbors(node)]
        #albero = nx.dfs_tree(self.G, node)

        return len(vicini)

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

        albero = nx.dfs_tree(self.G, start)

        print(albero.nodes)
        lista=[]
        albero = sorted(albero, key=lambda nodo:nodo.id)
        ## ALESSANDRO TOSO HA DETTO DI LASCIARLO PER DIMOSTRARE ALL'ILLUSTRE PROFESSORE FABRIZI LAMEBRTA
        ## CHE LE NOSTRE PICCOLE TESTOLINE CHE SEMBRANO DEGLI INSULTI ALLA PSICANALISI PER QUANTO INGORANTI
        ## E STUPIDE SONO RIUSCITE A PARTORIRE DUE METODOLOGIE PER CONCLUDERE L'ESERCIZIO, ENTRAMBI VALIDE!!!
        for nodo in albero:
            lista.append(nodo)

        #lista.pop(0)
        albero.pop(0)

        return albero