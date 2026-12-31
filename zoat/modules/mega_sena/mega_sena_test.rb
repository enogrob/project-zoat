require 'minitest/autorun'
require 'ripper'

class MegaSenaTest < Minitest::Test
  PATH = ENV.fetch('ZOAT_MODULE', File.expand_path('mega_sena.zoat', __dir__))
  SOURCE = File.read(PATH, encoding: 'UTF-8')

  def section(kind, name)
    SOURCE[/^#{kind} :#{name} do\n(.*?)^end$/m, 1] || flunk("Missing #{kind} #{name}")
  end

  def test_ruby_syntax
    assert Ripper.sexp(SOURCE), 'Invalid Ruby syntax'
  end

  def test_workflow_declarations
    %w[latest_mega_sena_draw analyze_mega_sena_draws generate_tickets fallback].each do |name|
      assert section('workflow', name)
    end
  end

  def test_agent_references
    agent = section('agent', 'mega_sena_agent')
    {'sources'=>'source', 'rags'=>'rag', 'strategies'=>'strategy', 'workflows'=>'workflow'}.each do |key, kind|
      refs = agent[/\b#{key}:\s*\[(.*?)\]/m, 1]
      refute_nil refs, "Missing #{key}"
      refs.scan(/:(\w+)/).flatten.each do |name|
        assert_match(/^#{kind} :#{name}\b/, SOURCE)
      end
    end
  end

  def test_condition_keyword_convention
    lines = Ripper.lex(SOURCE).select { |_, type, token, _| type == :on_label && token == 'when:' }.map { |pos, _, _, _| pos.first }
    assert_empty lines, 'Use on: instead of when: (proposed convention)'
  end

  def test_ticket_validation_declarations
    [['workflow','generate_tickets'], ['strategy','positive_approach'], ['strategy','negative_approach']].each do |kind,name|
      body = section(kind,name)
      validations = body.scan(/^\s*validate\s+((?:[^\n]*,\n[ \t]+)*[^\n]*)/).flatten.join(' ')
      %w[six_unique_numbers_per_ticket range_1_to_60 distinct_tickets].each do |rule|
        assert_includes validations, ":#{rule}", "#{name}: missing #{rule}"
      end
    end
  end

  def test_cache_preservation_declaration
    assert_match(/preserve :cache, on: :source_unavailable_or_validation_failed/, section('rag','mega_sena_history'))
  end

  def test_fallback_write_authorization_declaration
    assert_match(/require :author_approval, :host_authorization, before: :write/, section('workflow','fallback'))
  end
  def test_full_history_before_criteria
    {'negative_approach'=>'exclusion', 'positive_approach'=>'preference'}.each do |name, criterion|
      body = section('strategy', name)
      assert_includes body, 'require :validated_full_history'
      assert_includes body, 'deep_understand :historical_patterns'
      assert_includes body, ':statistical_significance'
      assert_operator body.index('deep_understand'), :<, body.index("request :#{criterion}_criteria")
      assert_operator body.index('wait :user_confirmation'), :<, body.index('generate :')
    end
  end

  def test_evidence_statistical_assessment
    body = section('strategy', 'evidence_approach')
    %w[statistical_significance multiple_testing effect_size sample_size].each do |rule|
      assert_includes body, ":#{rule}"
    end
  end
end
