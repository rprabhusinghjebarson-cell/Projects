from src.llms.huggingface_client import get_hf_token


def test_get_hf_token_is_optional() -> None:
    token = get_hf_token()

    assert token is None or isinstance(token, str)
