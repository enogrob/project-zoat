require 'minitest/autorun'
require 'ripper'

class ZoatSyntaxTest < Minitest::Test
  ROOT = File.expand_path('../../..', __dir__)

  def test_ruby_shaped_notation_parses_without_execution
    files = Dir.glob('{modules,catalogs}/**/*.zoat', base: ROOT).sort
    refute_empty files
    files.each do |file|
      source = File.read(File.join(ROOT, file), encoding: 'UTF-8')
      assert Ripper.sexp(source), "Ruby syntax error in #{file}"
    end
  end
end
