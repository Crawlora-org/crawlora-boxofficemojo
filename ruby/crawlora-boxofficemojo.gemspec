require_relative "lib/crawlora/boxofficemojo/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-boxofficemojo"
  spec.version = Crawlora::Boxofficemojo::VERSION
  spec.summary = "Box Office Mojo API client for Crawlora (21 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Box Office Mojo API. Access box office grosses, release calendars, weekend and annual charts, titles, franchises, brands, genres, and showdowns. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=boxofficemojo-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-boxofficemojo", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-boxofficemojo/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
