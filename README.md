# Strands Agents SDK を使用し Lambda 関数で Agent を実装しデプロイする。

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