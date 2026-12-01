// Fix mdBook copy button: strip baked-in line numbers (e.g. "1 contract Foo {")
// from the copied text. Numbers stay visible on the page (the book text refers
// to "line N"), but the clipboard receives clean, compilable code.
//
// Heuristic: a block is treated as line-numbered only if its lines start with
// a strictly sequential counter (1, 2, 3, ...) — so real code that happens to
// begin with a digit is never mangled.
(function () {
    function stripLineNumbers(text) {
        var lines = text.split('\n');
        var expected = 1;
        for (var i = 0; i < lines.length; i++) {
            if (i === lines.length - 1 && lines[i] === '') { continue; } // trailing newline
            var m = lines[i].match(/^(\d+)(?=[ \t]|$)/);
            if (!m || parseInt(m[1], 10) !== expected) { return text; }
            expected++;
        }
        // Strip the counter and exactly ONE separator, preserving the code's
        // own indentation. A bare-number line ("5") becomes an empty line.
        return lines.map(function (l) {
            return l.replace(/^\d+([ \t])(?=.)/, '').replace(/^\d+$/, '');
        }).join('\n');
    }

    // playground_text is mdBook's global (book.js) used by the ClipboardJS
    // "copy" callback. Wrap it once book.js has executed.
    function wrap() {
        if (typeof window.playground_text !== 'function' || window.playground_text.__linefix) { return; }
        var orig = window.playground_text;
        var wrapped = function (playground, hidden) {
            return stripLineNumbers(orig(playground, hidden));
        };
        wrapped.__linefix = true;
        window.playground_text = wrapped;
    }

    // book.js runs highlightBlock for all code nodes BEFORE this script loads
    // (mdbook emits additional-js after book.js), and an unregistered
    // "solidity" language is silently skipped. Highlight those blocks now.
    function highlightSolidity() {
        if (typeof window.hljs === 'undefined') { return; }
        // mdbook 0.4.40 bundles the legacy hljs API (highlightBlock);
        // newer builds expose highlightElement. Support both.
        var fn = window.hljs.highlightElement || window.hljs.highlightBlock;
        if (!fn) { return; }
        Array.from(document.querySelectorAll('code.language-solidity')).forEach(function (block) {
            if (!block.dataset.highlighted) { fn.call(window.hljs, block); }
        });
    }

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', function () { wrap(); highlightSolidity(); });
    } else {
        wrap(); highlightSolidity();
    }
})();
