# Ruby DSLs and ZOAT

ZOAT uses Ruby-shaped notation for LLM interpretation. Ruby DSL techniques help explain the syntax and possible host implementations. They do not establish that ZOAT executes Ruby or uses any particular metaprogramming technique.

## Ruby concepts

| Concept | Ruby behavior | Relevance to ZOAT |
| --- | --- | --- |
| Blocks and symbols | Blocks pass behavior to methods. Symbols identify named values. | Read nested declarations and identifiers. |
| Modules and classes | Modules organize behavior and can be included in classes. | Explain how a Ruby host could organize a DSL. |
| `define_method` | Defines a method dynamically from a block or callable. | Illustrate one way to build a Ruby DSL. |
| `method_missing` | Handles calls for which normal method lookup finds no method. | Explain dynamic dispatch and the need for accurate `respond_to_missing?` in Ruby implementations. |
| `instance_eval` | Evaluates a block or string in an object's context. | Explain how a Ruby DSL can change the receiver of calls. |
| Reflection | Ruby exposes method and object metadata. | Explain inspection in a host implementation. |

## Reading the notation

```ruby
intention "Explain request routing"

inquire :request_routing,
  agent: :reader,
  from: :rails_guides
```

In ZOAT this is a semantic request. The host may interpret it with available tools and permissions. Running this text in Ruby requires definitions for the calls and does not automatically provide retrieval.

A Rails routing declaration illustrates a separate executable DSL in the appropriate Rails context.

```ruby
resources :orders
```

Do not infer that ZOAT implements Rails routing or that a ZOAT declaration invokes Ruby metaprogramming.

## Discovery and references

Use `:zoat_knowledge` for the core language and semantic contract. Consult `:zoat_project_docs` for this repository's conventions. Use `:ruby_dsl_reference` for Ruby behavior and `:rails_guides` for Rails examples. When relevant and accessible, `:calibre` can provide additional book context. Preserve version, section and source links. Retrieve only what the question needs.

The catalogs describe sources and retrieval. Authorized document reads can serve as retrieval in the current session. Vector search, persistent indexes and external services require their own capabilities and authorization.

## References

- [ZOAT core documentation](https://github.com/ezoatworks/zoat/tree/main/docs)
- [ZOAT project documentation](https://github.com/enogrob/project-zoat/tree/main/docs)
- [Ruby 3.4 Module](https://docs.ruby-lang.org/en/3.4/Module.html)
- [Ruby 3.4 BasicObject](https://docs.ruby-lang.org/en/3.4/BasicObject.html)
- [Rails routing guide](https://guides.rubyonrails.org/routing.html)
