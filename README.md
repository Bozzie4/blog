---

[![build my Jekyll blog](https://github.com/Bozzie4/blog/actions/workflows/jekyll-build-deploy.yml/badge.svg)](https://github.com/Bozzie4/blog/actions/workflows/jekyll-build-deploy.yml)

# Jekyll

# Migration from Domino

I've used the generated files and this online tool to convert html to markdown.

Teamstudio Exporter proved to be useless.

<https://codebeautify.org/html-to-markdown>


# Install jekyll
ubuntu:

https://jekyllrb.com/docs/installation/ubuntu/

    sudo apt-get install ruby-full build-essential zlib1g-dev
    echo '# Install Ruby Gems to ~/gems' >> ~/.bashrc
    echo 'export GEM_HOME="$HOME/gems"' >> ~/.bashrc
    echo 'export PATH="$HOME/gems/bin:$PATH"' >> ~/.bashrc
    source ~/.bashrc
    gem install jekyll bundler

Install the gems from GemFile

    bundle install

On Ubuntu, to match Fedora

    mkdir ~/bin
    ln -s ~/gems/bin/bundle ~/bin/bundle

# Generate new site
For production:

    JEKYLL_ENV=production bundle exec jekyll serve --livereload

(test)

    bundle exec jekyll serve --livereload


# Nice example sites
https://aneejian.com/


# Simple jekyll search
https://github.com/christian-fei/Simple-Jekyll-Search

# Copy code to clipboard

https://remarkablemark.org/blog/2021/06/01/add-copy-code-to-clipboard-button-to-jeyll-site/