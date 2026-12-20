# Helpers that build publication lists from _data/publications.yml.
# Used by index.qmd, research.qmd and publications.qmd.
pubs <- yaml::read_yaml("_data/publications.yml")

year_key <- function(e) if (identical(e$year, "in press")) 9999 else as.numeric(e$year)
by_year <- function(x) x[order(-vapply(x, year_key, 0), seq_along(x))]
of_type <- function(type) Filter(function(e) e$type %in% type, pubs)

emit <- function(lines) cat(paste(lines, collapse = "\n"), "\n")

# Full list for one publication type
pub_list <- function(type) {
  x <- by_year(of_type(type))
  if (type == "book") {
    emit(vapply(x, function(e) paste0(
      "::: {.book-entry}\n![](", e$cover, "){fig-alt=\"Cover\"}\n\n:::: {}\n", e$cite,
      if (!is.null(e$note)) paste0("\n\n[", e$note, "]{.book-note}") else "",
      "\n::::\n:::\n"), ""))
  } else {
    emit(c("::: {.pub-list}", paste0("- ", vapply(x, `[[`, "", "cite")), ":::"))
  }
}

# "Selected work" list for one research area (link text = label)
selected <- function(area) {
  x <- by_year(Filter(function(e) area %in% e$featured, pubs))
  extra <- vapply(x, function(e) if (is.null(e$extra)) "" else paste0(" ", e$extra), "")
  emit(paste0("- [", vapply(x, `[[`, "", "label"), "](", vapply(x, `[[`, "", "url"), ")", extra))
}

# Newest n items (in press first), excluding conference papers
recent <- function(n = 5) {
  x <- head(by_year(of_type(c("article", "chapter", "book"))), n)
  emit(paste0("- ", vapply(x, `[[`, "", "cite")))
}
