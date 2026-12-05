# -*- coding: utf-8 -*-
"""检索质量评测：Recall@K 与 MRR

用法:
    python eval_retrieval.py --qa ../data/qa_pairs.json --topk 5

默认使用 mock 检索，接入真实服务时替换 retrieve() 即可。
"""
import argparse
import json
import os


def retrieve(question, topk):
    """TODO: 替换为真实检索接口调用

    示例:
        resp = requests.post(API + "/retrieve", json={"query": question, "topk": topk})
        return [item["doc_id"] for item in resp.json()["results"]]
    """
    return []


def evaluate(qa_pairs, topk):
    hit, mrr_sum = 0, 0.0
    for item in qa_pairs:
        q, gold = item["question"], item["gold_doc_id"]
        results = retrieve(q, topk)
        if gold in results:
            hit += 1
            rank = results.index(gold) + 1
            mrr_sum += 1.0 / rank
    n = len(qa_pairs) or 1
    return hit / n, mrr_sum / n


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--qa", default="../data/qa_pairs.json")
    parser.add_argument("--topk", type=int, default=5)
    args = parser.parse_args()

    path = os.path.join(os.path.dirname(__file__), args.qa)
    with open(path, encoding="utf-8") as f:
        qa_pairs = json.load(f)

    recall, mrr = evaluate(qa_pairs, args.topk)
    print("样本数: %d" % len(qa_pairs))
    print("Recall@%d: %.2f%%" % (args.topk, recall * 100))
    print("MRR: %.4f" % mrr)


if __name__ == "__main__":
    main()
