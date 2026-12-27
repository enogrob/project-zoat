# Animated infographic explanations

## Scope

Use motion when a change, sequence or relationship is easier to understand over time. The infographic skill retains its visual grammar and reference requirements. A cover remains a coherent overview. A context animation explains one local concept. Ask for direction when the role is unclear.

## Storyboard

1. Identify the source-backed concept, audience and the relationship to explain.
2. Select and inspect visual references using the infographic procedure. Carry their style cues into each independent scene without copying their subject or composition.
3. Describe the initial state, meaningful transitions and result. Mark what moves, what stays fixed and what each change means.
4. Plan timing for reading. Use a loop only when the return is understandable. Keep labels stable long enough to read and avoid rapid flashing or distracting movement.
5. Provide a static alternative and a text description of the full sequence. Offer a still image or user-controlled playback when motion may be uncomfortable.

## Output

GIF and animated WebP are possible delivery formats when supported. Check the target platform's format support, dimensions, file size and playback behavior. Use a suitable available renderer only when requested. A brief alone does not produce an animation. If rendering is unavailable, deliver the storyboard and report the limitation.

Inspect actual frames and playback when accessible. Check semantic order, visual consistency, contrast, text at reading size, transitions, looping and the static alternative. Record unavailable checks as unverified. Keep accepted scenes unchanged when revising a failed scene.

## Example

```ruby
intention "Explain retrieval in a RAG system"

apply_skill :zoat_visual_infograph

visual :retrieval_context do
  medium :animated
  format :gif
  sequence :question, :matching_passages, :assembled_context, :answer
  preserve :visual_language, :readability
  provide :static_alternative, :text_description
  review :semantic_accuracy, :playback, :legibility
end
```

This is conversational guidance. It supplies no renderer, execution environment or permission to publish.
