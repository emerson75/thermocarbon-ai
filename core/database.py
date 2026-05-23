from typing import Dict, List
from core.models import Feedstock, BiomassClass

class FeedstockDatabase:
    def __init__(self) -> None:
        self.feedstocks: Dict[str, Feedstock] = {}
        self._load_default_feedstocks()

    def _load_default_feedstocks(self) -> None:
        default_items = [
            Feedstock("Caroço de açaí", "Euterpe oleracea", BiomassClass.LIGNOCELULOSICA, 35, 38, 48, 5, 7, 0.88, "Passivo amazônico urbano e agroindustrial de alto volume.", 380),
            Feedstock("Macaúba", "Acrocomia aculeata", BiomassClass.OLEAGINOSA, 28, 34, 45, 6, 18, 0.76, "Resíduo fibroso e oleaginoso subaproveitado em cadeias agroindustriais.", 360),
            Feedstock("Casca de coco verde", "Cocos nucifera", BiomassClass.FIBROSA, 55, 32, 50, 7, 4, 0.82, "Resíduo volumoso, de lenta degradação e difícil compactação em aterros.", 420),
            Feedstock("Casca de coco seco", "Cocos nucifera", BiomassClass.FIBROSA, 18, 42, 43, 6, 5, 0.86, "Resíduo fibroso abundante com elevada resistência à degradação ambiental.", 450),
            Feedstock("Casca de arroz", "Oryza sativa", BiomassClass.MINERAL_CARBONACEA, 12, 30, 42, 18, 2, 0.74, "Resíduo agrícola com elevada fração silicosa e acúmulo sazonal.", 380),
            Feedstock("Bagaço de cana", "Saccharum officinarum", BiomassClass.LIGNOCELULOSICA, 48, 26, 58, 4, 3, 0.80, "Resíduo sucroenergético sazonal com elevado volume industrial.", 260),
            Feedstock("Serragem de madeira", None, BiomassClass.LIGNOCELULOSICA, 14, 44, 46, 3, 2, 0.91, "Resíduo madeireiro de ampla geração em serrarias e marcenarias.", 440),
            Feedstock("Madeira reflorestada", None, BiomassClass.LIGNOCELULOSICA, 20, 48, 44, 2, 2, 0.93, "Biomassa florestal renovável para uso energético e adsorvente.", 600),
            Feedstock("Caroço de oliva", "Olea europaea", BiomassClass.LIGNOCELULOSICA, 16, 39, 46, 5, 8, 0.84, "Resíduo agroindustrial oleaginoso de elevada dureza estrutural.", 310),
            Feedstock("Casca de café", "Coffea spp.", BiomassClass.LIGNOCELULOSICA, 22, 31, 51, 7, 4, 0.79, "Resíduo agrícola fermentativo e volumoso.", 260),
            Feedstock("Borra de café", "Coffea spp.", BiomassClass.OLEAGINOSA, 60, 25, 55, 4, 12, 0.65, "Resíduo urbano orgânico úmido com potencial oleaginoso residual.", 250),
            Feedstock("Casca de amendoim", "Arachis hypogaea", BiomassClass.LIGNOCELULOSICA, 12, 35, 52, 5, 7, 0.83, "Resíduo agroindustrial leve, volumoso e inflamável.", 290),
            Feedstock("Fibra de bambu", "Bambusoideae", BiomassClass.FIBROSA, 20, 45, 44, 3, 2, 0.95, "Resíduo fibroso de rápido crescimento e elevado potencial estrutural.", 550),
            Feedstock("Lodo industrial seco", None, BiomassClass.LODO_SECO, 18, 22, 31, 35, 1, 0.30, "Passivo industrial com elevada carga mineral e necessidade de estabilização.", 210),
            Feedstock("Lodo de ETE seco", None, BiomassClass.LODO_SECO, 20, 18, 34, 38, 1, 0.28, "Passivo sanitário de destinação complexa e elevada carga mineral.", 180),
            Feedstock("Poda urbana", None, BiomassClass.LIGNOCELULOSICA, 35, 33, 50, 6, 2, 0.78, "Resíduo municipal volumoso proveniente de manutenção urbana.", 320),
            Feedstock("Sabugo de milho", "Zea mays", BiomassClass.LIGNOCELULOSICA, 14, 34, 52, 5, 3, 0.82, "Resíduo agrícola abundante e subaproveitado.", 290),
            Feedstock("Fibra de sisal", "Agave sisalana", BiomassClass.FIBROSA, 13, 38, 48, 4, 2, 0.89, "Resíduo fibroso agrícola de alta resistência mecânica.", 340),
            Feedstock("Fibra de juta", "Corchorus spp.", BiomassClass.FIBROSA, 15, 37, 49, 5, 2, 0.87, "Resíduo vegetal fibroso de uso têxtil e agroindustrial.", 330),
            Feedstock("Casca de castanha", None, BiomassClass.LIGNOCELULOSICA, 10, 36, 48, 7, 9, 0.81, "Resíduo agroindustrial rígido e de elevada persistência ambiental.", 310),
            Feedstock("Papel residual", None, BiomassClass.LIGNOCELULOSICA, 8, 24, 62, 8, 1, 0.58, "Resíduo celulósico urbano passível de valorização carbonácea.", 220),
            Feedstock("Papelão reciclado", None, BiomassClass.LIGNOCELULOSICA, 9, 25, 60, 9, 1, 0.60, "Resíduo celulósico volumoso de ampla geração logística.", 230),
        ]
        for item in default_items:
            item.validate()
            self.feedstocks[item.name.lower()] = item

    def get(self, name: str) -> Feedstock:
        key = name.lower().strip()
        if key not in self.feedstocks:
            raise KeyError(f"Matéria-prima não cadastrada: {name}")
        return self.feedstocks[key]

    def list_all(self) -> List[Feedstock]:
        return list(self.feedstocks.values())
