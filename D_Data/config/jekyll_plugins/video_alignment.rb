# Count authored HTML blocks without changing their text. Both language columns
# share these CSS grid rows, including when JavaScript is disabled.
require 'nokogiri'

module VideoAlignment
  def video_row_span(vietnamese, english)
    blocks = [vietnamese, english].map do |html|
      Nokogiri::HTML.fragment(html.to_s).element_children.map(&:name)
    end
    unless blocks[0] == blocks[1]
      raise ArgumentError, 'Video essay VI/EN block structure differs; review the translation pairing before publishing.'
    end
    blocks[0].length + 1 # language label occupies the first shared row
  end
end

Liquid::Template.register_filter(VideoAlignment)
