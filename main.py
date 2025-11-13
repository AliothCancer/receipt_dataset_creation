from typing import Iterable
import polars as pl

def get_embeddings(sentences: Iterable[str]):
    from sentence_transformers import SentenceTransformer

    model = SentenceTransformer('paraphrase-multilingual-MiniLM-L12-v2')

    embeddings = model.encode(sentences)
    return embeddings


def get_data(path: str):
    return pl.read_csv(path)


def write_embeddings():
    data = get_data("../spesa-29_09_2025.csv")
    
    as_list = data[:,0].to_numpy()
    embd = get_embeddings(as_list)

    pl.from_numpy(embd).write_csv("embeddings.csv")



def main():
    import dataset_creation as dc
    
    df = pl.read_csv("./embeddings.csv")
    dc.send_to_rust(df)

if __name__ == "__main__":
    main()