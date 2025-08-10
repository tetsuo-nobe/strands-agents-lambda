# Strands Agents SDK を使用し Lambda 関数で Agent を実装しデプロイする。

* S3 バケットでセッション（対話履歴）を管理しているので、Lambda 関数の実行環境のライフサイクルに関わらず Agent と継続した対話が可能

1. SAM でデプロイ。バケット名を指定する。

1. 下記で呼び出し。ユニークな seesion_id を指定する。

    ```
    aws lambda invoke --function-name strands-agents-function \
          --region us-east-1 \
          --cli-binary-format raw-in-base64-out \
          --payload '{"prompt": "京都の観光地を１つ挙げて下さい?","session_id": "08101730"}' \
          output.json
    ```

1. 継続して呼び出し。同じ session_id を指定する。
    ```
    aws lambda invoke --function-name strands-agents-function \
          --region us-east-1 \
          --cli-binary-format raw-in-base64-out \
          --payload '{"prompt": "そこは京都駅から近いですか?","session_id": "08101730"}' \
          output.json
    ```

    ```
    aws lambda invoke --function-name strands-agents-function \
          --region us-east-1 \
          --cli-binary-format raw-in-base64-out \
          --payload '{"prompt": "その場所を、英語で表記してみてくれますか？","session_id": "08101730"}' \
          output.json
    ```