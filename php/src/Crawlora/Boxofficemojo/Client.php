<?php

declare(strict_types=1);

namespace Crawlora\Boxofficemojo;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'boxofficemojo';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 21;
    public const OPERATION_IDS = ["boxofficemojo-brand", "boxofficemojo-brands", "boxofficemojo-calendar", "boxofficemojo-calendar-changes", "boxofficemojo-calendar-date", "boxofficemojo-date-domestic", "boxofficemojo-franchise", "boxofficemojo-franchises", "boxofficemojo-genre", "boxofficemojo-genres", "boxofficemojo-lifetime-grosses", "boxofficemojo-release", "boxofficemojo-release-group", "boxofficemojo-showdown", "boxofficemojo-showdowns", "boxofficemojo-title", "boxofficemojo-weekend-domestic", "boxofficemojo-weekend-domestic-by-distributor", "boxofficemojo-weekend-domestic-estimates", "boxofficemojo-year-domestic", "boxofficemojo-year-worldwide"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"boxofficemojo-brand": {"bodyParam": null, "bodyRequired": false, "id": "boxofficemojo-brand", "method": "GET", "params": [{"description": "Box Office Mojo brand id", "in": "query", "name": "id", "type": "string", "x-example": "bn3732077058"}, {"description": "Box Office Mojo brand path", "in": "query", "name": "path", "type": "string", "x-example": "/brand/bn3732077058/"}, {"description": "Absolute https://www.boxofficemojo.com brand URL", "in": "query", "name": "url", "type": "string", "x-example": "https://www.boxofficemojo.com/brand/bn3732077058/"}, {"description": "Sort field", "enum": ["grossToDate", "maxNumTheaters", "openingWeekendGross", "openingNumTheaters", "releaseDate"], "in": "query", "name": "sort", "type": "string"}, {"description": "Sort direction", "enum": ["asc", "desc"], "in": "query", "name": "sortDir", "type": "string"}, {"description": "Row offset for pagination (page size 100)", "in": "query", "name": "offset", "type": "integer", "x-example": 0}], "path": "/boxofficemojo/brand", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "type": "string"}, {"in": "query", "name": "path", "type": "string"}, {"in": "query", "name": "url", "type": "string"}, {"enum": ["grossToDate", "maxNumTheaters", "openingWeekendGross", "openingNumTheaters", "releaseDate"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["asc", "desc"], "in": "query", "name": "sortDir", "type": "string"}, {"in": "query", "name": "offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "boxofficemojo-brands": {"bodyParam": null, "bodyRequired": false, "id": "boxofficemojo-brands", "method": "GET", "params": [{"description": "Sort field", "enum": ["totalGross", "numReleases", "grossToDate"], "in": "query", "name": "sort", "type": "string"}, {"description": "Sort direction", "enum": ["asc", "desc"], "in": "query", "name": "sortDir", "type": "string"}], "path": "/boxofficemojo/brands", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["totalGross", "numReleases", "grossToDate"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["asc", "desc"], "in": "query", "name": "sortDir", "type": "string"}], "security": ["ApiKeyAuth"]}, "boxofficemojo-calendar": {"bodyParam": null, "bodyRequired": false, "id": "boxofficemojo-calendar", "method": "GET", "params": [{"description": "Calendar year, from 1921 through 2100", "in": "query", "name": "year", "required": true, "type": "integer", "x-example": 2026}, {"description": "Calendar month, 1 through 12", "in": "query", "name": "month", "required": true, "type": "integer", "x-example": 9}], "path": "/boxofficemojo/calendar", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "year", "required": true, "type": "integer"}, {"in": "query", "name": "month", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "boxofficemojo-calendar-changes": {"bodyParam": null, "bodyRequired": false, "id": "boxofficemojo-calendar-changes", "method": "GET", "params": [{"description": "Changes page offset. Allowed values: 0, 30, 60, ... 780", "in": "query", "name": "offset", "type": "integer", "x-example": 0}], "path": "/boxofficemojo/calendar/changes", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "boxofficemojo-calendar-date": {"bodyParam": null, "bodyRequired": false, "id": "boxofficemojo-calendar-date", "method": "GET", "params": [{"description": "Calendar date in YYYY-MM-DD format", "in": "query", "name": "date", "required": true, "type": "string", "x-example": "2026-09-04"}], "path": "/boxofficemojo/calendar/date", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "date", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "boxofficemojo-date-domestic": {"bodyParam": null, "bodyRequired": false, "id": "boxofficemojo-date-domestic", "method": "GET", "params": [{"description": "Domestic box office date in YYYY-MM-DD format", "in": "query", "name": "date", "required": true, "type": "string", "x-example": "2025-12-25"}], "path": "/boxofficemojo/date/domestic", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "date", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "boxofficemojo-franchise": {"bodyParam": null, "bodyRequired": false, "id": "boxofficemojo-franchise", "method": "GET", "params": [{"description": "Box Office Mojo franchise id", "in": "query", "name": "id", "type": "string", "x-example": "fr541495045"}, {"description": "Box Office Mojo franchise path", "in": "query", "name": "path", "type": "string", "x-example": "/franchise/fr541495045/"}, {"description": "Absolute https://www.boxofficemojo.com franchise URL", "in": "query", "name": "url", "type": "string", "x-example": "https://www.boxofficemojo.com/franchise/fr541495045/"}, {"description": "Sort field", "enum": ["grossToDate", "maxNumTheaters", "openingWeekendGross", "openingNumTheaters", "releaseDate"], "in": "query", "name": "sort", "type": "string"}, {"description": "Sort direction", "enum": ["asc", "desc"], "in": "query", "name": "sortDir", "type": "string"}, {"description": "Row offset for pagination (page size 100)", "in": "query", "name": "offset", "type": "integer", "x-example": 0}], "path": "/boxofficemojo/franchise", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "type": "string"}, {"in": "query", "name": "path", "type": "string"}, {"in": "query", "name": "url", "type": "string"}, {"enum": ["grossToDate", "maxNumTheaters", "openingWeekendGross", "openingNumTheaters", "releaseDate"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["asc", "desc"], "in": "query", "name": "sortDir", "type": "string"}, {"in": "query", "name": "offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "boxofficemojo-franchises": {"bodyParam": null, "bodyRequired": false, "id": "boxofficemojo-franchises", "method": "GET", "params": [{"description": "Sort field", "enum": ["totalGross", "numReleases", "grossToDate"], "in": "query", "name": "sort", "type": "string"}, {"description": "Sort direction", "enum": ["asc", "desc"], "in": "query", "name": "sortDir", "type": "string"}], "path": "/boxofficemojo/franchises", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["totalGross", "numReleases", "grossToDate"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["asc", "desc"], "in": "query", "name": "sortDir", "type": "string"}], "security": ["ApiKeyAuth"]}, "boxofficemojo-genre": {"bodyParam": null, "bodyRequired": false, "id": "boxofficemojo-genre", "method": "GET", "params": [{"description": "Box Office Mojo genre id", "in": "query", "name": "id", "type": "string", "x-example": "sg3621777665"}, {"description": "Box Office Mojo genre path", "in": "query", "name": "path", "type": "string", "x-example": "/genre/sg3621777665/"}, {"description": "Absolute https://www.boxofficemojo.com genre URL", "in": "query", "name": "url", "type": "string", "x-example": "https://www.boxofficemojo.com/genre/sg3621777665/"}, {"description": "Sort field", "enum": ["grossToDate", "maxNumTheaters", "openingWeekendGross", "openingNumTheaters", "releaseDate"], "in": "query", "name": "sort", "type": "string"}, {"description": "Sort direction", "enum": ["asc", "desc"], "in": "query", "name": "sortDir", "type": "string"}, {"description": "Row offset for pagination (page size 100)", "in": "query", "name": "offset", "type": "integer", "x-example": 0}], "path": "/boxofficemojo/genre", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "type": "string"}, {"in": "query", "name": "path", "type": "string"}, {"in": "query", "name": "url", "type": "string"}, {"enum": ["grossToDate", "maxNumTheaters", "openingWeekendGross", "openingNumTheaters", "releaseDate"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["asc", "desc"], "in": "query", "name": "sortDir", "type": "string"}, {"in": "query", "name": "offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "boxofficemojo-genres": {"bodyParam": null, "bodyRequired": false, "id": "boxofficemojo-genres", "method": "GET", "params": [{"description": "Sort field", "enum": ["totalGross", "numTitles", "grossToDate"], "in": "query", "name": "sort", "type": "string"}, {"description": "Sort direction", "enum": ["asc", "desc"], "in": "query", "name": "sortDir", "type": "string"}], "path": "/boxofficemojo/genres", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["totalGross", "numTitles", "grossToDate"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["asc", "desc"], "in": "query", "name": "sortDir", "type": "string"}], "security": ["ApiKeyAuth"]}, "boxofficemojo-lifetime-grosses": {"bodyParam": null, "bodyRequired": false, "id": "boxofficemojo-lifetime-grosses", "method": "GET", "params": [{"description": "Chart area. Allowed values: worldwide, domestic", "enum": ["worldwide", "domestic"], "in": "query", "name": "area", "type": "string", "x-example": "worldwide"}, {"description": "Chart page offset. Allowed values: 0, 200, 400, 600, 800", "in": "query", "name": "offset", "type": "integer", "x-example": 0}], "path": "/boxofficemojo/lifetime-grosses", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["worldwide", "domestic"], "in": "query", "name": "area", "type": "string"}, {"in": "query", "name": "offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "boxofficemojo-release": {"bodyParam": null, "bodyRequired": false, "id": "boxofficemojo-release", "method": "GET", "params": [{"description": "Box Office Mojo release id", "in": "query", "name": "id", "type": "string", "x-example": "rl3389031937"}, {"description": "Box Office Mojo release path", "in": "query", "name": "path", "type": "string", "x-example": "/release/rl3389031937/"}, {"description": "Absolute https://www.boxofficemojo.com release URL", "in": "query", "name": "url", "type": "string", "x-example": "https://www.boxofficemojo.com/release/rl3389031937/"}], "path": "/boxofficemojo/release", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "type": "string"}, {"in": "query", "name": "path", "type": "string"}, {"in": "query", "name": "url", "type": "string"}], "security": ["ApiKeyAuth"]}, "boxofficemojo-release-group": {"bodyParam": null, "bodyRequired": false, "id": "boxofficemojo-release-group", "method": "GET", "params": [{"description": "Box Office Mojo release-group id", "in": "query", "name": "id", "type": "string", "x-example": "gr3486798341"}, {"description": "Box Office Mojo release-group path", "in": "query", "name": "path", "type": "string", "x-example": "/releasegroup/gr3486798341/"}, {"description": "Absolute https://www.boxofficemojo.com release-group URL", "in": "query", "name": "url", "type": "string", "x-example": "https://www.boxofficemojo.com/releasegroup/gr3486798341/"}], "path": "/boxofficemojo/release-group", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "type": "string"}, {"in": "query", "name": "path", "type": "string"}, {"in": "query", "name": "url", "type": "string"}], "security": ["ApiKeyAuth"]}, "boxofficemojo-showdown": {"bodyParam": null, "bodyRequired": false, "id": "boxofficemojo-showdown", "method": "GET", "params": [{"description": "Box Office Mojo showdown id", "in": "query", "name": "id", "type": "string", "x-example": "sd943519236"}, {"description": "Box Office Mojo showdown path", "in": "query", "name": "path", "type": "string", "x-example": "/showdown/sd943519236/"}, {"description": "Absolute https://www.boxofficemojo.com showdown URL", "in": "query", "name": "url", "type": "string", "x-example": "https://www.boxofficemojo.com/showdown/sd943519236/"}], "path": "/boxofficemojo/showdown", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "type": "string"}, {"in": "query", "name": "path", "type": "string"}, {"in": "query", "name": "url", "type": "string"}], "security": ["ApiKeyAuth"]}, "boxofficemojo-showdowns": {"bodyParam": null, "bodyRequired": false, "id": "boxofficemojo-showdowns", "method": "GET", "params": [], "path": "/boxofficemojo/showdowns", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "boxofficemojo-title": {"bodyParam": null, "bodyRequired": false, "id": "boxofficemojo-title", "method": "GET", "params": [{"description": "Box Office Mojo title id", "in": "query", "name": "id", "type": "string", "x-example": "tt0499549"}, {"description": "Box Office Mojo title path", "in": "query", "name": "path", "type": "string", "x-example": "/title/tt0499549/"}, {"description": "Absolute https://www.boxofficemojo.com title URL", "in": "query", "name": "url", "type": "string", "x-example": "https://www.boxofficemojo.com/title/tt0499549/"}], "path": "/boxofficemojo/title", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "type": "string"}, {"in": "query", "name": "path", "type": "string"}, {"in": "query", "name": "url", "type": "string"}], "security": ["ApiKeyAuth"]}, "boxofficemojo-weekend-domestic": {"bodyParam": null, "bodyRequired": false, "id": "boxofficemojo-weekend-domestic", "method": "GET", "params": [{"description": "Domestic weekend year, from 1982 through 2100", "in": "query", "name": "year", "required": true, "type": "integer", "x-example": 2025}, {"description": "Weekend number, 1 through 53", "in": "query", "name": "week", "required": true, "type": "integer", "x-example": 52}], "path": "/boxofficemojo/weekend/domestic", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "year", "required": true, "type": "integer"}, {"in": "query", "name": "week", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "boxofficemojo-weekend-domestic-by-distributor": {"bodyParam": null, "bodyRequired": false, "id": "boxofficemojo-weekend-domestic-by-distributor", "method": "GET", "params": [{"description": "Domestic weekend year, from 1982 through 2100", "in": "query", "name": "year", "required": true, "type": "integer", "x-example": 2025}, {"description": "Weekend number, 1 through 53", "in": "query", "name": "week", "required": true, "type": "integer", "x-example": 52}], "path": "/boxofficemojo/weekend/domestic/by-distributor", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "year", "required": true, "type": "integer"}, {"in": "query", "name": "week", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "boxofficemojo-weekend-domestic-estimates": {"bodyParam": null, "bodyRequired": false, "id": "boxofficemojo-weekend-domestic-estimates", "method": "GET", "params": [{"description": "Domestic weekend year, from 1982 through 2100", "in": "query", "name": "year", "required": true, "type": "integer", "x-example": 2025}, {"description": "Weekend number, 1 through 53", "in": "query", "name": "week", "required": true, "type": "integer", "x-example": 52}], "path": "/boxofficemojo/weekend/domestic/estimates", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "year", "required": true, "type": "integer"}, {"in": "query", "name": "week", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "boxofficemojo-year-domestic": {"bodyParam": null, "bodyRequired": false, "id": "boxofficemojo-year-domestic", "method": "GET", "params": [{"description": "Domestic box office year, from 1977 through 2100", "in": "query", "name": "year", "required": true, "type": "integer", "x-example": 2025}], "path": "/boxofficemojo/year/domestic", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "year", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "boxofficemojo-year-worldwide": {"bodyParam": null, "bodyRequired": false, "id": "boxofficemojo-year-worldwide", "method": "GET", "params": [{"description": "Box office year, from 1977 through 2100", "in": "query", "name": "year", "required": true, "type": "integer", "x-example": 2025}], "path": "/boxofficemojo/year/worldwide", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "year", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-boxofficemojo-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function brand(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("boxofficemojo-brand", $params, $responseType);
    }
    public function brands(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("boxofficemojo-brands", $params, $responseType);
    }
    public function calendar(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("boxofficemojo-calendar", $params, $responseType);
    }
    public function calendar_changes(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("boxofficemojo-calendar-changes", $params, $responseType);
    }
    public function calendar_date(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("boxofficemojo-calendar-date", $params, $responseType);
    }
    public function date_domestic(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("boxofficemojo-date-domestic", $params, $responseType);
    }
    public function franchise(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("boxofficemojo-franchise", $params, $responseType);
    }
    public function franchises(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("boxofficemojo-franchises", $params, $responseType);
    }
    public function genre(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("boxofficemojo-genre", $params, $responseType);
    }
    public function genres(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("boxofficemojo-genres", $params, $responseType);
    }
    public function lifetime_grosses(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("boxofficemojo-lifetime-grosses", $params, $responseType);
    }
    public function release(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("boxofficemojo-release", $params, $responseType);
    }
    public function release_group(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("boxofficemojo-release-group", $params, $responseType);
    }
    public function showdown(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("boxofficemojo-showdown", $params, $responseType);
    }
    public function showdowns(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("boxofficemojo-showdowns", $params, $responseType);
    }
    public function title(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("boxofficemojo-title", $params, $responseType);
    }
    public function weekend_domestic(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("boxofficemojo-weekend-domestic", $params, $responseType);
    }
    public function weekend_domestic_by_distributor(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("boxofficemojo-weekend-domestic-by-distributor", $params, $responseType);
    }
    public function weekend_domestic_estimates(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("boxofficemojo-weekend-domestic-estimates", $params, $responseType);
    }
    public function year_domestic(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("boxofficemojo-year-domestic", $params, $responseType);
    }
    public function year_worldwide(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("boxofficemojo-year-worldwide", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
