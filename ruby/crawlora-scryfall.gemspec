require_relative "lib/crawlora/scryfall/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-scryfall"
  spec.version = Crawlora::Scryfall::VERSION
  spec.summary = "Scryfall API client for Crawlora (22 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Scryfall API. Access Magic: The Gathering cards, sets, rulings, bulk data, and batch card lookup. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=scryfall-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-scryfall", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-scryfall/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
