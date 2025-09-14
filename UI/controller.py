import flet as ft


class Controller:
    def __init__(self, view, model):
        # the view, with the graphical elements of the UI
        self._view = view
        # the model, which implements the logic of the program and holds the data
        self._model = model

    def handleBuildGraph(self, e):
        self._model.buildGraph(int(self._view._ddYear1.value), int(self._view._ddYear2.value))
        n, a = self._model.getGraphDetails()
        self._view._txtGraphDetails.controls.clear()
        self._view._txtGraphDetails.controls.append(ft.Text(f"Grafo correttamente creato."))
        self._view._txtGraphDetails.controls.append(ft.Text(f"Numero di nodi: {n}."))
        self._view._txtGraphDetails.controls.append(ft.Text(f"Numero di archi: {a}."))
        self._view.update_page()

    def handlePrintDetails(self, e):
        pass

    def handleCercaDreamChampionship(self, e):
        pass

    def fillDD(self):
        years = self._model.getYears()
        for year in years:
            self._view._ddYear1.options.append(ft.dropdown.Option(year))
            self._view._ddYear2.options.append(ft.dropdown.Option(year))
