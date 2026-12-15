require "json"
require "minitest/autorun"
require "crawlora/boxofficemojo"

class PlatformClientTest < Minitest::Test
  def test_operation_allowlist_and_mocked_request
    calls = []
    transport = lambda do |url, headers, timeout|
      calls << [url, headers, timeout]
      { status: 200, headers: { "content-type" => "application/json" }, body: '{"ok":true}' }
    end
    client = Crawlora::Boxofficemojo::Client.new(
      api_key: "test-key",
      base_url: "https://api.example.test/api/v1",
      transport: transport
    )

    result = client.request("boxofficemojo-year-worldwide", JSON.parse("{\"year\": 2024}"))
    assert_equal({ "ok" => true }, result)
    assert_equal 1, calls.length
    assert calls.first[0].start_with?("https://api.example.test/api/v1/boxofficemojo/year/worldwide"), calls.first[0]
    assert_equal ["test-key"], calls.first[1]["x-api-key"]
    assert_equal 21, Crawlora::Boxofficemojo::Client.operation_count
    default_client = Crawlora::Boxofficemojo::Client.new(api_key: "test-key", transport: transport)
    assert_equal "https://api.crawlora.net/api/v1", default_client.base_url
    assert_raises(Crawlora::Boxofficemojo::Errors::ClientError) do
      client.request("unlisted-operation")
    end
  ensure
    client&.close
    default_client&.close
  end
end
