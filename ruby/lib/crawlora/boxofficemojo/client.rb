require "json"
require "net/http"
require "uri"

module Crawlora
  module Boxofficemojo
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"boxofficemojo-brand": {"bodyParam": null, "bodyRequired": false, "id": "boxofficemojo-brand", "method": "GET", "params": [{"description": "Box Office Mojo brand id", "in": "query", "name": "id", "type": "string", "x-example": "bn3732077058"}, {"description": "Box Office Mojo brand path", "in": "query", "name": "path", "type": "string", "x-example": "/brand/bn3732077058/"}, {"description": "Absolute https://www.boxofficemojo.com brand URL", "in": "query", "name": "url", "type": "string", "x-example": "https://www.boxofficemojo.com/brand/bn3732077058/"}, {"description": "Sort field", "enum": ["grossToDate", "maxNumTheaters", "openingWeekendGross", "openingNumTheaters", "releaseDate"], "in": "query", "name": "sort", "type": "string"}, {"description": "Sort direction", "enum": ["asc", "desc"], "in": "query", "name": "sortDir", "type": "string"}, {"description": "Row offset for pagination (page size 100)", "in": "query", "name": "offset", "type": "integer", "x-example": 0}], "path": "/boxofficemojo/brand", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "type": "string"}, {"in": "query", "name": "path", "type": "string"}, {"in": "query", "name": "url", "type": "string"}, {"enum": ["grossToDate", "maxNumTheaters", "openingWeekendGross", "openingNumTheaters", "releaseDate"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["asc", "desc"], "in": "query", "name": "sortDir", "type": "string"}, {"in": "query", "name": "offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "boxofficemojo-brands": {"bodyParam": null, "bodyRequired": false, "id": "boxofficemojo-brands", "method": "GET", "params": [{"description": "Sort field", "enum": ["totalGross", "numReleases", "grossToDate"], "in": "query", "name": "sort", "type": "string"}, {"description": "Sort direction", "enum": ["asc", "desc"], "in": "query", "name": "sortDir", "type": "string"}], "path": "/boxofficemojo/brands", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["totalGross", "numReleases", "grossToDate"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["asc", "desc"], "in": "query", "name": "sortDir", "type": "string"}], "security": ["ApiKeyAuth"]}, "boxofficemojo-calendar": {"bodyParam": null, "bodyRequired": false, "id": "boxofficemojo-calendar", "method": "GET", "params": [{"description": "Calendar year, from 1921 through 2100", "in": "query", "name": "year", "required": true, "type": "integer", "x-example": 2026}, {"description": "Calendar month, 1 through 12", "in": "query", "name": "month", "required": true, "type": "integer", "x-example": 9}], "path": "/boxofficemojo/calendar", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "year", "required": true, "type": "integer"}, {"in": "query", "name": "month", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "boxofficemojo-calendar-changes": {"bodyParam": null, "bodyRequired": false, "id": "boxofficemojo-calendar-changes", "method": "GET", "params": [{"description": "Changes page offset. Allowed values: 0, 30, 60, ... 780", "in": "query", "name": "offset", "type": "integer", "x-example": 0}], "path": "/boxofficemojo/calendar/changes", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "boxofficemojo-calendar-date": {"bodyParam": null, "bodyRequired": false, "id": "boxofficemojo-calendar-date", "method": "GET", "params": [{"description": "Calendar date in YYYY-MM-DD format", "in": "query", "name": "date", "required": true, "type": "string", "x-example": "2026-09-04"}], "path": "/boxofficemojo/calendar/date", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "date", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "boxofficemojo-date-domestic": {"bodyParam": null, "bodyRequired": false, "id": "boxofficemojo-date-domestic", "method": "GET", "params": [{"description": "Domestic box office date in YYYY-MM-DD format", "in": "query", "name": "date", "required": true, "type": "string", "x-example": "2025-12-25"}], "path": "/boxofficemojo/date/domestic", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "date", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "boxofficemojo-franchise": {"bodyParam": null, "bodyRequired": false, "id": "boxofficemojo-franchise", "method": "GET", "params": [{"description": "Box Office Mojo franchise id", "in": "query", "name": "id", "type": "string", "x-example": "fr541495045"}, {"description": "Box Office Mojo franchise path", "in": "query", "name": "path", "type": "string", "x-example": "/franchise/fr541495045/"}, {"description": "Absolute https://www.boxofficemojo.com franchise URL", "in": "query", "name": "url", "type": "string", "x-example": "https://www.boxofficemojo.com/franchise/fr541495045/"}, {"description": "Sort field", "enum": ["grossToDate", "maxNumTheaters", "openingWeekendGross", "openingNumTheaters", "releaseDate"], "in": "query", "name": "sort", "type": "string"}, {"description": "Sort direction", "enum": ["asc", "desc"], "in": "query", "name": "sortDir", "type": "string"}, {"description": "Row offset for pagination (page size 100)", "in": "query", "name": "offset", "type": "integer", "x-example": 0}], "path": "/boxofficemojo/franchise", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "type": "string"}, {"in": "query", "name": "path", "type": "string"}, {"in": "query", "name": "url", "type": "string"}, {"enum": ["grossToDate", "maxNumTheaters", "openingWeekendGross", "openingNumTheaters", "releaseDate"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["asc", "desc"], "in": "query", "name": "sortDir", "type": "string"}, {"in": "query", "name": "offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "boxofficemojo-franchises": {"bodyParam": null, "bodyRequired": false, "id": "boxofficemojo-franchises", "method": "GET", "params": [{"description": "Sort field", "enum": ["totalGross", "numReleases", "grossToDate"], "in": "query", "name": "sort", "type": "string"}, {"description": "Sort direction", "enum": ["asc", "desc"], "in": "query", "name": "sortDir", "type": "string"}], "path": "/boxofficemojo/franchises", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["totalGross", "numReleases", "grossToDate"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["asc", "desc"], "in": "query", "name": "sortDir", "type": "string"}], "security": ["ApiKeyAuth"]}, "boxofficemojo-genre": {"bodyParam": null, "bodyRequired": false, "id": "boxofficemojo-genre", "method": "GET", "params": [{"description": "Box Office Mojo genre id", "in": "query", "name": "id", "type": "string", "x-example": "sg3621777665"}, {"description": "Box Office Mojo genre path", "in": "query", "name": "path", "type": "string", "x-example": "/genre/sg3621777665/"}, {"description": "Absolute https://www.boxofficemojo.com genre URL", "in": "query", "name": "url", "type": "string", "x-example": "https://www.boxofficemojo.com/genre/sg3621777665/"}, {"description": "Sort field", "enum": ["grossToDate", "maxNumTheaters", "openingWeekendGross", "openingNumTheaters", "releaseDate"], "in": "query", "name": "sort", "type": "string"}, {"description": "Sort direction", "enum": ["asc", "desc"], "in": "query", "name": "sortDir", "type": "string"}, {"description": "Row offset for pagination (page size 100)", "in": "query", "name": "offset", "type": "integer", "x-example": 0}], "path": "/boxofficemojo/genre", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "type": "string"}, {"in": "query", "name": "path", "type": "string"}, {"in": "query", "name": "url", "type": "string"}, {"enum": ["grossToDate", "maxNumTheaters", "openingWeekendGross", "openingNumTheaters", "releaseDate"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["asc", "desc"], "in": "query", "name": "sortDir", "type": "string"}, {"in": "query", "name": "offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "boxofficemojo-genres": {"bodyParam": null, "bodyRequired": false, "id": "boxofficemojo-genres", "method": "GET", "params": [{"description": "Sort field", "enum": ["totalGross", "numTitles", "grossToDate"], "in": "query", "name": "sort", "type": "string"}, {"description": "Sort direction", "enum": ["asc", "desc"], "in": "query", "name": "sortDir", "type": "string"}], "path": "/boxofficemojo/genres", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["totalGross", "numTitles", "grossToDate"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["asc", "desc"], "in": "query", "name": "sortDir", "type": "string"}], "security": ["ApiKeyAuth"]}, "boxofficemojo-lifetime-grosses": {"bodyParam": null, "bodyRequired": false, "id": "boxofficemojo-lifetime-grosses", "method": "GET", "params": [{"description": "Chart area. Allowed values: worldwide, domestic", "enum": ["worldwide", "domestic"], "in": "query", "name": "area", "type": "string", "x-example": "worldwide"}, {"description": "Chart page offset. Allowed values: 0, 200, 400, 600, 800", "in": "query", "name": "offset", "type": "integer", "x-example": 0}], "path": "/boxofficemojo/lifetime-grosses", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["worldwide", "domestic"], "in": "query", "name": "area", "type": "string"}, {"in": "query", "name": "offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "boxofficemojo-release": {"bodyParam": null, "bodyRequired": false, "id": "boxofficemojo-release", "method": "GET", "params": [{"description": "Box Office Mojo release id", "in": "query", "name": "id", "type": "string", "x-example": "rl3389031937"}, {"description": "Box Office Mojo release path", "in": "query", "name": "path", "type": "string", "x-example": "/release/rl3389031937/"}, {"description": "Absolute https://www.boxofficemojo.com release URL", "in": "query", "name": "url", "type": "string", "x-example": "https://www.boxofficemojo.com/release/rl3389031937/"}], "path": "/boxofficemojo/release", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "type": "string"}, {"in": "query", "name": "path", "type": "string"}, {"in": "query", "name": "url", "type": "string"}], "security": ["ApiKeyAuth"]}, "boxofficemojo-release-group": {"bodyParam": null, "bodyRequired": false, "id": "boxofficemojo-release-group", "method": "GET", "params": [{"description": "Box Office Mojo release-group id", "in": "query", "name": "id", "type": "string", "x-example": "gr3486798341"}, {"description": "Box Office Mojo release-group path", "in": "query", "name": "path", "type": "string", "x-example": "/releasegroup/gr3486798341/"}, {"description": "Absolute https://www.boxofficemojo.com release-group URL", "in": "query", "name": "url", "type": "string", "x-example": "https://www.boxofficemojo.com/releasegroup/gr3486798341/"}], "path": "/boxofficemojo/release-group", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "type": "string"}, {"in": "query", "name": "path", "type": "string"}, {"in": "query", "name": "url", "type": "string"}], "security": ["ApiKeyAuth"]}, "boxofficemojo-showdown": {"bodyParam": null, "bodyRequired": false, "id": "boxofficemojo-showdown", "method": "GET", "params": [{"description": "Box Office Mojo showdown id", "in": "query", "name": "id", "type": "string", "x-example": "sd943519236"}, {"description": "Box Office Mojo showdown path", "in": "query", "name": "path", "type": "string", "x-example": "/showdown/sd943519236/"}, {"description": "Absolute https://www.boxofficemojo.com showdown URL", "in": "query", "name": "url", "type": "string", "x-example": "https://www.boxofficemojo.com/showdown/sd943519236/"}], "path": "/boxofficemojo/showdown", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "type": "string"}, {"in": "query", "name": "path", "type": "string"}, {"in": "query", "name": "url", "type": "string"}], "security": ["ApiKeyAuth"]}, "boxofficemojo-showdowns": {"bodyParam": null, "bodyRequired": false, "id": "boxofficemojo-showdowns", "method": "GET", "params": [], "path": "/boxofficemojo/showdowns", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "boxofficemojo-title": {"bodyParam": null, "bodyRequired": false, "id": "boxofficemojo-title", "method": "GET", "params": [{"description": "Box Office Mojo title id", "in": "query", "name": "id", "type": "string", "x-example": "tt0499549"}, {"description": "Box Office Mojo title path", "in": "query", "name": "path", "type": "string", "x-example": "/title/tt0499549/"}, {"description": "Absolute https://www.boxofficemojo.com title URL", "in": "query", "name": "url", "type": "string", "x-example": "https://www.boxofficemojo.com/title/tt0499549/"}], "path": "/boxofficemojo/title", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "type": "string"}, {"in": "query", "name": "path", "type": "string"}, {"in": "query", "name": "url", "type": "string"}], "security": ["ApiKeyAuth"]}, "boxofficemojo-weekend-domestic": {"bodyParam": null, "bodyRequired": false, "id": "boxofficemojo-weekend-domestic", "method": "GET", "params": [{"description": "Domestic weekend year, from 1982 through 2100", "in": "query", "name": "year", "required": true, "type": "integer", "x-example": 2025}, {"description": "Weekend number, 1 through 53", "in": "query", "name": "week", "required": true, "type": "integer", "x-example": 52}], "path": "/boxofficemojo/weekend/domestic", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "year", "required": true, "type": "integer"}, {"in": "query", "name": "week", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "boxofficemojo-weekend-domestic-by-distributor": {"bodyParam": null, "bodyRequired": false, "id": "boxofficemojo-weekend-domestic-by-distributor", "method": "GET", "params": [{"description": "Domestic weekend year, from 1982 through 2100", "in": "query", "name": "year", "required": true, "type": "integer", "x-example": 2025}, {"description": "Weekend number, 1 through 53", "in": "query", "name": "week", "required": true, "type": "integer", "x-example": 52}], "path": "/boxofficemojo/weekend/domestic/by-distributor", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "year", "required": true, "type": "integer"}, {"in": "query", "name": "week", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "boxofficemojo-weekend-domestic-estimates": {"bodyParam": null, "bodyRequired": false, "id": "boxofficemojo-weekend-domestic-estimates", "method": "GET", "params": [{"description": "Domestic weekend year, from 1982 through 2100", "in": "query", "name": "year", "required": true, "type": "integer", "x-example": 2025}, {"description": "Weekend number, 1 through 53", "in": "query", "name": "week", "required": true, "type": "integer", "x-example": 52}], "path": "/boxofficemojo/weekend/domestic/estimates", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "year", "required": true, "type": "integer"}, {"in": "query", "name": "week", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "boxofficemojo-year-domestic": {"bodyParam": null, "bodyRequired": false, "id": "boxofficemojo-year-domestic", "method": "GET", "params": [{"description": "Domestic box office year, from 1977 through 2100", "in": "query", "name": "year", "required": true, "type": "integer", "x-example": 2025}], "path": "/boxofficemojo/year/domestic", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "year", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "boxofficemojo-year-worldwide": {"bodyParam": null, "bodyRequired": false, "id": "boxofficemojo-year-worldwide", "method": "GET", "params": [{"description": "Box office year, from 1977 through 2100", "in": "query", "name": "year", "required": true, "type": "integer", "x-example": 2025}], "path": "/boxofficemojo/year/worldwide", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "year", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["boxofficemojo-brand", "boxofficemojo-brands", "boxofficemojo-calendar", "boxofficemojo-calendar-changes", "boxofficemojo-calendar-date", "boxofficemojo-date-domestic", "boxofficemojo-franchise", "boxofficemojo-franchises", "boxofficemojo-genre", "boxofficemojo-genres", "boxofficemojo-lifetime-grosses", "boxofficemojo-release", "boxofficemojo-release-group", "boxofficemojo-showdown", "boxofficemojo-showdowns", "boxofficemojo-title", "boxofficemojo-weekend-domestic", "boxofficemojo-weekend-domestic-by-distributor", "boxofficemojo-weekend-domestic-estimates", "boxofficemojo-year-domestic", "boxofficemojo-year-worldwide"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-boxofficemojo-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('brand') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('boxofficemojo-brand', params, response_type: response_type)
      end
      define_method('brands') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('boxofficemojo-brands', params, response_type: response_type)
      end
      define_method('calendar') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('boxofficemojo-calendar', params, response_type: response_type)
      end
      define_method('calendar_changes') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('boxofficemojo-calendar-changes', params, response_type: response_type)
      end
      define_method('calendar_date') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('boxofficemojo-calendar-date', params, response_type: response_type)
      end
      define_method('date_domestic') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('boxofficemojo-date-domestic', params, response_type: response_type)
      end
      define_method('franchise') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('boxofficemojo-franchise', params, response_type: response_type)
      end
      define_method('franchises') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('boxofficemojo-franchises', params, response_type: response_type)
      end
      define_method('genre') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('boxofficemojo-genre', params, response_type: response_type)
      end
      define_method('genres') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('boxofficemojo-genres', params, response_type: response_type)
      end
      define_method('lifetime_grosses') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('boxofficemojo-lifetime-grosses', params, response_type: response_type)
      end
      define_method('release') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('boxofficemojo-release', params, response_type: response_type)
      end
      define_method('release_group') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('boxofficemojo-release-group', params, response_type: response_type)
      end
      define_method('showdown') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('boxofficemojo-showdown', params, response_type: response_type)
      end
      define_method('showdowns') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('boxofficemojo-showdowns', params, response_type: response_type)
      end
      define_method('title') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('boxofficemojo-title', params, response_type: response_type)
      end
      define_method('weekend_domestic') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('boxofficemojo-weekend-domestic', params, response_type: response_type)
      end
      define_method('weekend_domestic_by_distributor') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('boxofficemojo-weekend-domestic-by-distributor', params, response_type: response_type)
      end
      define_method('weekend_domestic_estimates') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('boxofficemojo-weekend-domestic-estimates', params, response_type: response_type)
      end
      define_method('year_domestic') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('boxofficemojo-year-domestic', params, response_type: response_type)
      end
      define_method('year_worldwide') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('boxofficemojo-year-worldwide', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
